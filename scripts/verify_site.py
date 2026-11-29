#!/usr/bin/env python3
"""Verify static site links, assets, credits, search index, overflow, and Playwright headless rendering."""

from __future__ import annotations

import functools
import http.server
import json
import re
import socketserver
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MD_DIR = ROOT / "markdown"
MANIFEST = json.loads((ROOT / "source" / "image_manifest.json").read_text(encoding="utf-8"))


def check_files_and_links() -> None:
    assert (DOCS / ".nojekyll").exists(), "Missing docs/.nojekyll"
    assert (DOCS / "index.html").exists(), "Missing docs/index.html"
    assert (DOCS / "videos.html").exists(), "Missing docs/videos.html"
    assert (DOCS / "credits.html").exists(), "Missing docs/credits.html"
    assert (DOCS / "assets" / "avatars" / "le-an.png").exists(), "Missing docs/assets/avatars/le-an.png"
    assert (DOCS / "assets" / "js" / "search-index.json").exists(), "Missing docs/assets/js/search-index.json"
    assert (MD_DIR / "README.md").exists(), "Missing markdown/README.md"
    assert (MD_DIR / "CREDITS.md").exists(), "Missing markdown/CREDITS.md"
    assert (ROOT / "README.md").exists(), "Missing root README.md"

    search_idx = json.loads((DOCS / "assets" / "js" / "search-index.json").read_text(encoding="utf-8"))
    assert len(search_idx) == 19 + 9 + 11 + 1, f"Expected 40 search index items, got {len(search_idx)}"

    cats = list((DOCS / "categories").glob("*.html"))
    guides = list((DOCS / "guides").glob("*.html"))
    md_guides = list((MD_DIR / "guides").glob("*.md"))
    assert len(cats) == 9, f"Expected 9 categories, got {len(cats)}"
    assert len(guides) == 19, f"Expected 19 guides, got {len(guides)}"
    assert len(md_guides) == 19, f"Expected 19 md guides, got {len(md_guides)}"

    # Verify 66/66 images
    for item in MANIFEST:
        p = DOCS / "assets" / "images" / item["out_filename"]
        assert p.exists() and p.stat().st_size > 0, f"Missing image: {p}"
        with Image.open(p) as im:
            im.verify()

    # Verify 5 videos
    vids = list((DOCS / "assets" / "videos").glob("*.mp4"))
    assert len(vids) == 5, f"Expected 5 videos, got {len(vids)}"
    for v in vids:
        assert v.stat().st_size < 50 * 1024 * 1024, f"Video too large: {v}"

    # Verify total docs size < 150 MB
    total_bytes = sum(p.stat().st_size for p in DOCS.rglob("*") if p.is_file())
    total_mb = total_bytes / (1024 * 1024)
    print(f"Total docs/ size: {total_mb:.2f} MB")
    assert total_mb < 150, f"docs/ too large: {total_mb:.2f} MB"

    # Check all local href/src in all 31 HTML files
    html_files = [DOCS / "index.html", DOCS / "videos.html", DOCS / "credits.html"] + cats + guides
    broken = []
    abs_bad = []
    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        for attr in ("href", "src"):
            for m in re.finditer(rf'{attr}="([^"]+)"', txt):
                val = m.group(1)
                if val.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                if val.startswith("/"):
                    abs_bad.append((str(hf.relative_to(ROOT)), attr, val))
                    continue
                target_path = (hf.parent / val.split("#")[0]).resolve()
                if not target_path.exists():
                    broken.append((str(hf.relative_to(ROOT)), attr, val))
    assert not abs_bad, f"Root-relative links found: {abs_bad[:10]}"
    assert not broken, f"Broken local links/assets: {broken[:10]}"
    print(f"Verified {len(html_files)} HTML files: 0 broken links, 0 root-relative paths.")


def check_playwright() -> None:
    out_shots = Path("/tmp/verify_site")
    out_shots.mkdir(parents=True, exist_ok=True)

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DOCS))
    handler.log_message = lambda *args, **kwargs: None

    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        base = f"http://127.0.0.1:{port}"

        pages_to_test = [
            ("index.html", "index"),
            ("videos.html", "videos"),
            ("credits.html", "credits"),
            ("categories/marketing.html", "cat_marketing"),
            ("guides/grok-bot-101.html", "guide_101"),
            ("guides/grok-bot-for-post-sales.html", "guide_postsales"),
            ("guides/designing-grok-bot-with-grok-bot.html", "guide_design"),
        ]

        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()

            errors = []
            http_bad = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("response", lambda r: http_bad.append((r.status, r.url)) if r.status >= 400 and "fonts." not in r.url else None)

            for rel, name in pages_to_test:
                page.goto(f"{base}/{rel}", wait_until="networkidle")
                page.evaluate("() => document.fonts.ready")
                if rel == "index.html":
                    theme_default = page.evaluate("() => document.documentElement.getAttribute('data-theme')")
                    assert theme_default == "light", f"Expected default light theme on index.html, got {theme_default}"
                    path_steps = page.locator("#learning-path .path-step").count()
                    assert path_steps == 3, f"Expected 3 learning path steps, got {path_steps}"
                    page.click("[data-theme-toggle]")
                    theme_dark = page.evaluate("() => document.documentElement.getAttribute('data-theme')")
                    assert theme_dark == "dark", f"Expected dark theme after toggle, got {theme_dark}"
                    page.screenshot(path=str(out_shots / "index_dark_desktop.png"))
                    page.click("[data-theme-toggle]")
                    theme_back = page.evaluate("() => document.documentElement.getAttribute('data-theme')")
                    assert theme_back == "light", f"Expected light theme after toggling back, got {theme_back}"
                page.evaluate("""async () => {
                    document.querySelectorAll('img[loading="lazy"]').forEach(img => { img.loading = 'eager'; });
                    for (let y = 0; y <= document.body.scrollHeight; y += 600) {
                        window.scrollTo(0, y);
                        await new Promise(r => setTimeout(r, 80));
                    }
                    window.scrollTo(0, 0);
                    await Promise.all(Array.from(document.querySelectorAll('img[src]')).map(img => {
                        if (img.complete && img.naturalWidth > 0) return Promise.resolve();
                        return new Promise(res => {
                            img.addEventListener('load', res, { once: true });
                            img.addEventListener('error', res, { once: true });
                            setTimeout(res, 5000);
                        });
                    }));
                }""")
                page.wait_for_load_state("networkidle")
                broken_imgs = page.evaluate("""() => {
                    return Array.from(document.querySelectorAll('img[src]')).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
                }""")
                assert not broken_imgs, f"Broken imgs on {rel}: {broken_imgs}"
                overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                assert overflow <= 1, f"Horizontal overflow on desktop {rel}: +{overflow}px"
                page.screenshot(path=str(out_shots / f"{name}_desktop.png"))

            # Test Cmd/Ctrl+K command palette on guide page (verifies relative prefix resolution)
            page.goto(f"{base}/guides/grok-bot-101.html", wait_until="networkidle")
            page.click("[data-open-search]")
            page.fill("#cmd-input", "marketing")
            page.wait_for_selector("#cmd-results .cmd-item")
            cmd_count = page.locator("#cmd-results .cmd-item").count()
            assert cmd_count >= 1, "Expected command palette matches for 'marketing'"

            # Mobile check on index, credits, and guide_101
            page.set_viewport_size({"width": 390, "height": 844})
            for rel, name in [("index.html", "index"), ("credits.html", "credits"), ("guides/grok-bot-101.html", "guide_101")]:
                page.goto(f"{base}/{rel}", wait_until="networkidle")
                overflow_m = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                assert overflow_m <= 1, f"Horizontal overflow on mobile {rel}: +{overflow_m}px"
                page.screenshot(path=str(out_shots / f"{name}_mobile.png"))

            browser.close()
        httpd.shutdown()

        assert not errors, f"Console/Page errors: {errors}"
        assert not http_bad, f"HTTP >= 400 responses: {http_bad}"
        print(f"Playwright verified {len(pages_to_test)} pages (desktop + mobile) & Cmd+K palette ({cmd_count} hits): 0 errors, 0 overflow, 0 broken images.")


def main() -> None:
    check_files_and_links()
    check_playwright()
    print("ALL SITE VERIFICATION PASSED!")


if __name__ == "__main__":
    main()
