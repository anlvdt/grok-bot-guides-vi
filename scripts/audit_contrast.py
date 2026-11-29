#!/usr/bin/env python3
"""Audit text/background contrast of every visible component on every page.

Checks each page in light + dark theme, at desktop (1280px) and mobile (375px), in three states:
  - rest:  every element that directly holds visible text
  - hover: every distinct link/button (deduplicated by tag + class) while hovered
  - focus: the same controls while keyboard-focused
WCAG thresholds: 4.5:1 for normal text, 3:1 for large text (>= 24px, or >= 18.66px bold).

Usage: python3 scripts/audit_contrast.py [--json out.json]
Exit code 1 when any failure is found.
"""

from __future__ import annotations

import functools
import http.server
import json
import socketserver
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# Runs in the page. Returns contrast info for `el` (or every text element when el is null).
PROBE_JS = r"""
(target) => {
  const parse = (c) => {
    if (!c) return null;
    let m = c.match(/rgba?\(([^)]+)\)/);
    if (m) {
      const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
      return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1];
    }
    m = c.match(/color\(srgb ([^)]+)\)/);
    if (m) {
      const p = m[1].split(/[ \/]+/).filter(Boolean).map(Number);
      return [p[0] * 255, p[1] * 255, p[2] * 255, p.length > 3 ? p[3] : 1];
    }
    return null;
  };
  const over = (top, bot) => {
    const a = top[3];
    return [top[0] * a + bot[0] * (1 - a), top[1] * a + bot[1] * (1 - a), top[2] * a + bot[2] * (1 - a), 1];
  };
  const lum = (c) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
  };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

  function bgOf(el) {
    const layers = [];
    let image = false;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none' && n !== document.body) image = true;
      const c = parse(cs.backgroundColor);
      if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; }
    }
    let base = parse(getComputedStyle(document.body).backgroundColor) || [255, 255, 255, 1];
    if (base[3] < 1) base = over(base, [255, 255, 255, 1]);
    for (let i = layers.length - 1; i >= 0; i--) base = over(layers[i], base);
    return { bg: base, image };
  }

  function describe(el) {
    const parts = [];
    for (let n = el; n && n.nodeType === 1 && parts.length < 4; n = n.parentElement) {
      let s = n.tagName.toLowerCase();
      if (n.id) s += '#' + n.id;
      if (n.classList.length) s += '.' + [...n.classList].slice(0, 3).join('.');
      parts.unshift(s);
    }
    return parts.join(' > ');
  }

  function check(el) {
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return null;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return null;
    let op = 1;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) op *= Number(getComputedStyle(n).opacity);
    if (op < 0.05) return null;
    const fg0 = parse(cs.color);
    if (!fg0) return null;
    const { bg, image } = bgOf(el);
    const fg = over([fg0[0], fg0[1], fg0[2], fg0[3] * op], bg);
    const size = parseFloat(cs.fontSize);
    const bold = Number(cs.fontWeight) >= 700;
    const large = size >= 24 || (size >= 18.66 && bold);
    const need = large ? 3 : 4.5;
    const cr = ratio(fg, bg);
    const text = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 50);
    return { sel: describe(el), text, ratio: Math.round(cr * 100) / 100, need, image,
             fg: cs.color, bg: `rgb(${bg.slice(0, 3).map(Math.round).join(',')})` };
  }

  if (target) return check(target);
  const out = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const t = walker.currentNode;
    if (!t.textContent.trim()) continue;
    const el = t.parentElement;
    if (!el || seen.has(el) || el.closest('script,style,noscript,[aria-hidden="true"]')) continue;
    if (el.closest('.cmd-palette:not(.open), .lightbox:not(.open), .mobile-drawer:not(.open), .nav-dropdown:not(.open) .nav-dropdown-menu')) continue;
    seen.add(el);
    const res = check(el);
    if (res) out.push(res);
  }
  return out;
}
"""

CONTROLS_JS = r"""
() => {
  const keys = new Set();
  const out = [];
  document.querySelectorAll('a, button, summary, .filter-pill').forEach((el, i) => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1 || getComputedStyle(el).visibility === 'hidden') return;
    if (el.closest('.cmd-palette, .lightbox, .mobile-drawer:not(.open), .nav-dropdown-menu, .prose')) {
      if (!el.closest('.prose')) return;
    }
    if (!(el.innerText || '').trim()) return;
    const cat = el.closest('[data-cat-accent]')?.getAttribute('data-cat-accent') || '';
    const key = el.tagName + '|' + el.className + '|' + cat + '|' + (el.closest('.prose') ? 'p' : '') + '|' + (el.parentElement?.className || '');
    if (keys.has(key)) return;
    keys.add(key);
    el.setAttribute('data-audit-id', String(i));
    out.push(String(i));
  });
  return out;
}
"""


# Layout problems per component: clipped text, unlabeled controls, small touch targets (mobile).
LAYOUT_JS = r"""
(mobile) => {
  const out = [];
  const desc = (el) => {
    const parts = [];
    for (let n = el; n && n.nodeType === 1 && parts.length < 4; n = n.parentElement) {
      let s = n.tagName.toLowerCase();
      if (n.classList.length) s += '.' + [...n.classList].slice(0, 3).join('.');
      parts.unshift(s);
    }
    return parts.join(' > ');
  };
  const visible = (el) => {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' &&
      !el.closest('.cmd-palette:not(.open), .lightbox:not(.open), .mobile-drawer:not(.open), .nav-dropdown:not(.open) .nav-dropdown-menu, [hidden], details:not([open]) > :not(summary)') &&
      !el.classList.contains('h-anchor'); // permalink '#' is hidden on touch devices
  };
  document.querySelectorAll('body *').forEach((el) => {
    if (!visible(el) || el.closest('svg, pre, .table-wrap, video')) return;
    const cs = getComputedStyle(el);
    const hasText = [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
    if (!hasText) return;
    const clipX = /hidden|clip/.test(cs.overflowX) && el.scrollWidth > el.clientWidth + 1 && cs.textOverflow !== 'ellipsis';
    const clipY = /hidden|clip/.test(cs.overflowY) && el.scrollHeight > el.clientHeight + 2 && cs.webkitLineClamp === 'none';
    if (clipX || clipY) out.push({ kind: 'clipped-text', sel: desc(el), text: el.innerText.trim().slice(0, 50) });
  });
  document.querySelectorAll('a, button, summary, input').forEach((el) => {
    if (!visible(el)) return;
    const name = (el.getAttribute('aria-label') || el.innerText || el.title || el.value || el.getAttribute('placeholder') || '').trim();
    if (!name && !el.querySelector('img[alt]:not([alt=""])')) out.push({ kind: 'no-accessible-name', sel: desc(el), text: '' });
    if (mobile && !el.closest('.prose p, .prose li, .prose td, .footer-credit, .breadcrumb, .lead')) {
      const r = el.getBoundingClientRect();
      if (r.width < 28 || r.height < 28) out.push({ kind: 'small-touch-target', sel: desc(el), text: `${Math.round(r.width)}×${Math.round(r.height)} ${(el.innerText || '').trim().slice(0, 30)}` });
    }
  });
  return out;
}
"""


def text_nodes_in(page, audit_id: str) -> list[dict]:
    """Contrast of the control itself plus every text-holding descendant."""
    return page.evaluate(
        """([id, probe]) => {
            const el = document.querySelector(`[data-audit-id="${id}"]`);
            if (!el) return [];
            const fn = eval(probe);
            const targets = [el, ...el.querySelectorAll('*')].filter(n =>
              [...n.childNodes].some(c => c.nodeType === 3 && c.textContent.trim()));
            return targets.map(fn).filter(Boolean);
        }""",
        [audit_id, PROBE_JS],
    )


def serve() -> tuple[socketserver.TCPServer, int]:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args) -> None:  # keep audit output readable
            pass

    handler = functools.partial(Quiet, directory=str(DOCS))
    class Server(socketserver.ThreadingTCPServer):
        daemon_threads = True

        def handle_error(self, request, client_address) -> None:  # browser aborts video downloads: not an error
            pass

    httpd = Server(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]


def main() -> int:
    # 404.html uses absolute /grok-bot-guides-vi/ paths (served at any depth), so it is checked on the live site
    pages = sorted(str(p.relative_to(DOCS)) for p in DOCS.rglob("*.html") if p.name != "404.html")
    httpd, port = serve()
    failures: dict[tuple, dict] = {}
    layout: dict[tuple, dict] = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for theme in ("light", "dark"):
            for vw, vh, label in ((1280, 900, "desktop"), (375, 812, "mobile")):
                ctx = browser.new_context(viewport={"width": vw, "height": vh}, reduced_motion="reduce")
                ctx.add_init_script(f"try{{localStorage.setItem('gb-theme-v2','{theme}')}}catch(e){{}}")
                page = ctx.new_page()
                for rel in pages:
                    page.goto(f"http://127.0.0.1:{port}/{rel}", wait_until="load")
                    page.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important}")
                    results = [("rest", r) for r in page.evaluate(f"({PROBE_JS})(null)")]
                    for issue in page.evaluate(f"({LAYOUT_JS})({'true' if label == 'mobile' else 'false'})"):
                        lk = (issue["kind"], issue["sel"])
                        li = layout.setdefault(lk, {**issue, "pages": set(), "viewports": set()})
                        li["pages"].add(rel)
                        li["viewports"].add(label)
                    for aid in page.evaluate(CONTROLS_JS):
                        loc = page.locator(f'[data-audit-id="{aid}"]').first
                        for state in ("hover", "focus"):
                            try:
                                loc.scroll_into_view_if_needed(timeout=1500)
                                if state == "hover":
                                    loc.hover(timeout=1500, force=True)
                                else:
                                    page.mouse.move(0, 0)
                                    loc.focus(timeout=1500)
                                    page.keyboard.press("Shift")  # keyboard modality for :focus-visible
                            except Exception:
                                continue
                            results += [(state, r) for r in text_nodes_in(page, aid)]
                        page.mouse.move(0, 0)
                    for state, r in results:
                        if r["ratio"] >= r["need"] or r["image"] and r["ratio"] >= 3:
                            continue
                        key = (r["sel"], state, theme)
                        f = failures.setdefault(key, {**r, "state": state, "theme": theme, "viewports": set(), "pages": set()})
                        f["viewports"].add(label)
                        f["pages"].add(rel)
                        f["ratio"] = min(f["ratio"], r["ratio"])
                ctx.close()
        browser.close()
    httpd.shutdown()

    rows = sorted(failures.values(), key=lambda f: f["ratio"])
    for f in rows:
        pages_s = ", ".join(sorted(f["pages"])[:3]) + (f" (+{len(f['pages']) - 3})" if len(f["pages"]) > 3 else "")
        print(f"[{f['ratio']:>5} < {f['need']}] {f['theme']:5} {f['state']:5} {'/'.join(sorted(f['viewports'])):14} "
              f"{f['sel']}  «{f['text']}»  fg={f['fg']} bg={f['bg']}{' (over image)' if f['image'] else ''}  ← {pages_s}")
    for li in sorted(layout.values(), key=lambda x: x["kind"]):
        pages_s = ", ".join(sorted(li["pages"])[:3]) + (f" (+{len(li['pages']) - 3})" if len(li["pages"]) > 3 else "")
        print(f"[{li['kind']}] {'/'.join(sorted(li['viewports']))} {li['sel']}  «{li['text']}»  ← {pages_s}")
    print(f"\n{len(layout)} layout issues (clipped text, unlabeled controls, small touch targets).")
    print(f"\n{len(rows)} contrast failures across {len(pages)} pages × 2 themes × 2 viewports × rest/hover/focus.")
    if "--json" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--json") + 1])
        out.write_text(json.dumps([{**f, "pages": sorted(f["pages"]), "viewports": sorted(f["viewports"])} for f in rows],
                                  ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if rows or layout else 0


if __name__ == "__main__":
    raise SystemExit(main())
