#!/usr/bin/env python3
"""Build static Vietnamese website in docs/, Markdown bundle in markdown/, and root README.md."""

from __future__ import annotations

import html as html_lib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTENT_VI = ROOT / "content_vi"
SITE_META = json.loads((CONTENT_VI / "site_meta_vi.json").read_text(encoding="utf-8"))
SITE_DATA = json.loads((ROOT / "source" / "site_data.json").read_text(encoding="utf-8"))
DOCS = ROOT / "docs"
MD_DIR = ROOT / "markdown"

GITHUB_REPO_URL = "https://github.com/anlvdt/grok-bot-guides-vi"
PAGES_URL = "https://anlvdt.github.io/grok-bot-guides-vi/"

CAT_ORDER = [
    "getting-started",
    "design",
    "product",
    "engineering",
    "support",
    "marketing",
    "recruiting",
    "sales",
    "legal",
]


def load_guides() -> dict[str, dict[str, Any]]:
    guides = {}
    for p in sorted((CONTENT_VI / "guides").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        guides[d["slug"]] = d
    return guides


def rewrite_links_html(raw_html: str, prefix: str, valid_slugs: set[str]) -> str:
    """Rewrite internal /bot/guides/... links to relative HTML links and add target=_blank for external links."""
    def repl(m: re.Match[str]) -> str:
        href = m.group(1)
        if href.startswith("/bot/guides/"):
            tail = href.split("/bot/guides/")[-1].strip("/")
            if tail in CAT_ORDER:
                return f'href="{prefix}categories/{tail}.html"'
            if tail in valid_slugs:
                return f'href="{prefix}guides/{tail}.html"'
            return f'href="https://x.ai{href}" target="_blank" rel="noopener noreferrer"'
        if href == "/bot/guides" or href == "/bot/guides/":
            return f'href="{prefix}index.html"'
        if href.startswith("/"):
            return f'href="https://x.ai{href}" target="_blank" rel="noopener noreferrer"'
        if href.startswith("http://") or href.startswith("https://"):
            return f'href="{href}" target="_blank" rel="noopener noreferrer"'
        return f'href="{href}"'

    return re.sub(r'href="([^"]+)"', repl, raw_html)


def html_inline_to_md(raw_html: str, valid_slugs: set[str]) -> str:
    s = raw_html
    def link_repl(m: re.Match[str]) -> str:
        href, text = m.group(1), m.group(2)
        text = re.sub(r"<[^>]+>", "", text)
        if href.startswith("/bot/guides/"):
            tail = href.split("/bot/guides/")[-1].strip("/")
            if tail in valid_slugs:
                return f"[{text}](./{tail}.md)"
            return f"[{text}](https://x.ai{href})"
        if href.startswith("/"):
            return f"[{text}](https://x.ai{href})"
        return f"[{text}]({href})"

    s = re.sub(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', link_repl, s, flags=re.S)
    s = re.sub(r"<strong>(.*?)</strong>", r"**\1**", s, flags=re.S)
    s = re.sub(r"<em>(.*?)</em>", r"*\1*", s, flags=re.S)
    s = re.sub(r"<code>(.*?)</code>", r"`\1`", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "  \n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html_lib.unescape(s)


def slugify_heading(text: str, idx: int) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return f"{base or 'sec'}-{idx}"


def render_shell(title: str, description: str, prefix: str, active_nav: str, body_html: str) -> str:
    cats = SITE_META["categories"]
    nav_items = [
        f'<a class="nav-link {"active" if active_nav == "index" else ""}" href="{prefix}index.html">Trang chủ</a>'
    ]
    for c in CAT_ORDER:
        cm = cats[c]
        cls = "active" if active_nav == c else ""
        nav_items.append(f'<a class="nav-link {cls}" href="{prefix}categories/{c}.html">{html_lib.escape(cm["name_vi"])}</a>')
    nav_items.append(f'<a class="nav-link {"active" if active_nav == "videos" else ""}" href="{prefix}videos.html">Series Video</a>')

    return f"""<!DOCTYPE html>
<html lang="vi" data-theme="dark">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{html_lib.escape(title)} · Hướng dẫn Grok Bot</title>
  <meta name="description" content="{html_lib.escape(description)}"/>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet"/>
  <link rel="stylesheet" href="{prefix}assets/css/style.css"/>
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{prefix}index.html">
        <span class="brand-mark" aria-hidden="true"><i></i><i></i></span>
        <span>Hướng dẫn Grok Bot</span>
      </a>
      <nav class="nav-links" aria-label="Chuyên mục">
        {"".join(nav_items)}
      </nav>
      <div class="header-actions">
        <button class="icon-btn" type="button" data-theme-toggle>☀ Sáng</button>
        <a class="icon-btn" href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub</a>
      </div>
    </div>
  </header>

  {body_html}

  <div class="container">
    <section class="cta-box">
      <h2>{html_lib.escape(SITE_META["site"]["cta_title"])}</h2>
      <p>{html_lib.escape(SITE_META["site"]["cta_subtitle"])}</p>
      <div class="hero-actions" style="justify-content:center;">
        <a class="btn btn-primary" href="https://x.ai/bot" target="_blank" rel="noopener noreferrer">{html_lib.escape(SITE_META["site"]["cta_primary"])}</a>
        <a class="btn" href="https://x.ai/bot/guides" target="_blank" rel="noopener noreferrer">Xem bản gốc tiếng Anh (x.ai)</a>
      </div>
    </section>
  </div>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div>Bản chuyển ngữ tiếng Việt toàn phần (19 hướng dẫn, 66 hình ảnh Việt hóa, 5 video minh họa) từ <a href="https://x.ai/bot/guides" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">x.ai/bot/guides</a>.</div>
      <div>Lưu trữ tại <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">anlvdt/grok-bot-guides-vi</a></div>
    </div>
  </footer>

  <div id="lightbox" class="lightbox" aria-hidden="true"><img alt=""/></div>
  <script src="{prefix}assets/js/main.js"></script>
</body>
</html>"""


def build_index(guides: dict[str, dict[str, Any]]) -> None:
    cats = SITE_META["categories"]
    cat_counts = {c: 0 for c in CAT_ORDER}
    for g in guides.values():
        cs = g.get("category_slug", "")
        if cs in cat_counts:
            cat_counts[cs] += 1

    # Featured 5
    featured_cards = []
    for slug in SITE_META["featured_slugs"]:
        g = guides[slug]
        first_img = next((b["localized_filename"] for b in g["blocks"] if b["type"] == "image"), "")
        thumb_html = f'<img class="guide-thumb" src="./assets/images/{first_img}" alt="{html_lib.escape(g["title"])}" loading="lazy"/>' if first_img else ""
        featured_cards.append(f"""
        <a class="guide-card" href="./guides/{slug}.html">
          {thumb_html}
          <div class="guide-card-body">
            <div class="guide-meta-row">
              <span class="badge">{html_lib.escape(g["category_name_vi"])}</span>
              <span>{html_lib.escape(g.get("date_display", ""))}</span>
            </div>
            <h3>{html_lib.escape(g["title"])}</h3>
            <p>{html_lib.escape(g["subtitle"])}</p>
          </div>
        </a>""")

    # Categories grid
    cat_cards = []
    for c in CAT_ORDER:
        cm = cats[c]
        cat_cards.append(f"""
        <a class="cat-card" href="./categories/{c}.html">
          <div class="cat-card-top">
            <h3>{html_lib.escape(cm["name_vi"])}</h3>
            <span class="badge">{len(next(x["guides"] for x in SITE_DATA["categories"] if x["slug"] == c))} bài</span>
          </div>
          <p>{html_lib.escape(cm["description_vi"])}</p>
        </a>""")

    # All 19 guides (order from site_data["articles"])
    filter_pills = ['<button class="filter-pill active" type="button" data-filter="all">Tất cả (19)</button>']
    for c in CAT_ORDER:
        filter_pills.append(f'<button class="filter-pill" type="button" data-filter="{c}">{html_lib.escape(cats[c]["name_vi"])}</button>')

    all_cards = []
    for meta in SITE_DATA["articles"]:
        slug = meta["slug"]
        g = guides[slug]
        search_blob = f"{g['title']} {g['subtitle']} {g['category_name_vi']} {g.get('author_name', '')}"
        all_cards.append(f"""
        <a class="guide-card" href="./guides/{slug}.html" data-guide-card data-cat="{g['category_slug']}" data-search="{html_lib.escape(search_blob)}">
          <div class="guide-card-body">
            <div class="guide-meta-row">
              <span class="badge">{html_lib.escape(g["category_name_vi"])}</span>
              <span>{html_lib.escape(g.get("author_name", ""))}</span>
            </div>
            <h3>{html_lib.escape(g["title"])}</h3>
            <p>{html_lib.escape(g["subtitle"])}</p>
          </div>
        </a>""")

    body = f"""
    <main class="container">
      <section class="hero">
        <div class="hero-kicker">Chuyển ngữ tiếng Việt 100% từ x.ai/bot/guides · 19 bài · 66 ảnh Việt hóa</div>
        <h1>{html_lib.escape(SITE_META["site"]["title"])}</h1>
        <p class="lead">{html_lib.escape(SITE_META["site"]["hero_description"])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#all-guides">Xem toàn bộ 19 hướng dẫn</a>
          <a class="btn" href="./videos.html">Series 11 Video Lồng Tiếng Việt</a>
        </div>
      </section>

      <section class="section">
        <div class="section-head"><h2>{html_lib.escape(SITE_META["site"]["categories_heading"])}</h2></div>
        <div class="cat-grid">{"".join(cat_cards)}</div>
      </section>

      <section class="section">
        <div class="section-head"><h2>{html_lib.escape(SITE_META["site"]["featured_heading"])}</h2></div>
        <div class="featured-grid">{"".join(featured_cards)}</div>
      </section>

      <section class="section" id="all-guides">
        <div class="section-head">
          <h2>{html_lib.escape(SITE_META["site"]["all_guides_heading"])}</h2>
          <div class="search-box">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
            <input id="guide-search" type="search" placeholder="{html_lib.escape(SITE_META["site"]["search_placeholder"])}" aria-label="Tìm kiếm hướng dẫn"/>
          </div>
        </div>
        <div class="filter-bar">
          <div class="pill-group">{"".join(filter_pills)}</div>
        </div>
        <div class="guides-grid">{"".join(all_cards)}</div>
      </section>
    </main>"""

    (DOCS / "index.html").write_text(
        render_shell("Trang chủ", SITE_META["site"]["tagline"], "./", "index", body),
        encoding="utf-8",
    )


def build_categories(guides: dict[str, dict[str, Any]]) -> None:
    for cat_raw in SITE_DATA["categories"]:
        slug = cat_raw["slug"]
        cm = SITE_META["categories"][slug]

        guide_cards = []
        for g_slug in cat_raw["guides"]:
            g = guides[g_slug]
            first_img = next((b["localized_filename"] for b in g["blocks"] if b["type"] == "image"), "")
            thumb_html = f'<img class="guide-thumb" src="../assets/images/{first_img}" alt="{html_lib.escape(g["title"])}" loading="lazy"/>' if first_img else ""
            guide_cards.append(f"""
            <a class="guide-card" href="../guides/{g_slug}.html">
              {thumb_html}
              <div class="guide-card-body">
                <div class="guide-meta-row">
                  <span class="badge">{html_lib.escape(g["category_name_vi"])}</span>
                  <span>{html_lib.escape(g.get("date_display", ""))}</span>
                </div>
                <h3>{html_lib.escape(g["title"])}</h3>
                <p>{html_lib.escape(g["subtitle"])}</p>
              </div>
            </a>""")

        watch_html = ""
        if cm.get("watch_videos_vi"):
            vcards = []
            for v in cm["watch_videos_vi"]:
                spk = f"Diễn giả: {html_lib.escape(v['speaker'])}" if v.get("speaker") else "xAI / Grok Bot Team"
                vcards.append(f"""
                <div class="vs-card">
                  <div class="vs-head">
                    <span class="vs-ep">{v['ep']}</span>
                    <span class="badge">{v['duration']}</span>
                  </div>
                  <h3>{html_lib.escape(v['title_vi'])}</h3>
                  <div class="vs-meta">{spk}</div>
                  <div class="hero-actions" style="margin-top:8px;">
                    <a class="btn" href="../videos.html#{v['ep'].lower()}">Xem thông tin Series</a>
                    <a class="btn" href="{v['src']}" target="_blank" rel="noopener noreferrer">Video gốc (.webm)</a>
                  </div>
                </div>""")
            watch_html = f"""
            <section class="section">
              <div class="section-head"><h2>{html_lib.escape(SITE_META["site"]["watch_heading"])}</h2></div>
              <div class="video-series-grid">{"".join(vcards)}</div>
            </section>"""

        bots_html = ""
        if cm.get("recommended_bots_vi"):
            bcards = []
            for b in cm["recommended_bots_vi"]:
                av = b.get("avatar_filename", "")
                av_img = f'<img class="avatar" src="../assets/avatars/{av}" alt="{html_lib.escape(b["creatorName"])}"/>' if av else ""
                bcards.append(f"""
                <a class="bot-item" href="https://x.ai/bot/{b['id']}" target="_blank" rel="noopener noreferrer">
                  <div class="bot-item-head">
                    {av_img}
                    <div>
                      <h4>{html_lib.escape(b["name"])}</h4>
                      <div class="creator">bởi {html_lib.escape(b["creatorName"])}</div>
                    </div>
                  </div>
                  <p>{html_lib.escape(b["oneLiner_vi"])}</p>
                </a>""")
            bots_html = f"""
            <section class="section">
              <div class="section-head"><h2>{html_lib.escape(SITE_META["site"]["recommended_bots_heading"])}</h2></div>
              <div class="bots-grid">{"".join(bcards)}</div>
            </section>"""

        body = f"""
        <main class="container">
          <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="../index.html">Hướng dẫn</a><span>/</span><span>{html_lib.escape(cm["name_vi"])}</span>
          </nav>
          <section class="hero" style="padding-top:16px;">
            <h1>{html_lib.escape(cm["title_vi"])}</h1>
            <p class="lead">{html_lib.escape(cm["description_vi"])}</p>
          </section>
          <section class="section">
            <div class="section-head"><h2>Bài hướng dẫn ({len(cat_raw["guides"])})</h2></div>
            <div class="featured-grid">{"".join(guide_cards)}</div>
          </section>
          {watch_html}
          {bots_html}
        </main>"""

        (DOCS / "categories" / f"{slug}.html").write_text(
            render_shell(cm["title_vi"], cm["description_vi"], "../", slug, body),
            encoding="utf-8",
        )


def build_articles(guides: dict[str, dict[str, Any]]) -> None:
    valid_slugs = set(guides.keys())
    order_slugs = [a["slug"] for a in SITE_DATA["articles"]]

    for pos, slug in enumerate(order_slugs):
        g = guides[slug]
        cat_slug = g["category_slug"]
        cat_name_vi = g["category_name_vi"]

        toc_items = []
        blocks_html = []
        h_idx = 0
        for b in g["blocks"]:
            t = b["type"]
            if t == "heading":
                h_idx += 1
                lvl = min(max(int(b.get("level", 2)), 2), 4)
                hid = slugify_heading(b["text"], h_idx)
                blocks_html.append(f'<h{lvl} id="{hid}">{html_lib.escape(b["text"])}</h{lvl}>')
                if lvl in (2, 3):
                    cls = "toc-h3" if lvl == 3 else ""
                    toc_items.append(f'<li><a class="{cls}" href="#{hid}">{html_lib.escape(b["text"])}</a></li>')
            elif t == "paragraph":
                inner = rewrite_links_html(b.get("html") or html_lib.escape(b["text"]), "../", valid_slugs)
                blocks_html.append(f"<p>{inner}</p>")
            elif t == "list":
                tag = "ol" if b.get("ordered") else "ul"
                lis = []
                for it in b.get("items", []):
                    inner = rewrite_links_html(it.get("html") or html_lib.escape(it["text"]), "../", valid_slugs)
                    lis.append(f"<li>{inner}</li>")
                blocks_html.append(f"<{tag}>{''.join(lis)}</{tag}>")
            elif t == "blockquote":
                inner = rewrite_links_html(b.get("html") or html_lib.escape(b["text"]), "../", valid_slugs)
                blocks_html.append(f"<blockquote>{inner}</blockquote>")
            elif t == "code":
                code_txt = html_lib.escape(b["text"])
                blocks_html.append(f"""
                <div class="code-wrap">
                  <div class="code-header">
                    <span>Prompt / Cấu hình mẫu</span>
                    <button class="copy-btn" type="button">Sao chép</button>
                  </div>
                  <pre><code>{code_txt}</code></pre>
                </div>""")
            elif t == "table":
                ths = "".join(f'<th>{rewrite_links_html(h.get("html") or html_lib.escape(h["text"]), "../", valid_slugs)}</th>' for h in b.get("headers", []))
                trs = []
                for row in b.get("rows", []):
                    tds = "".join(f'<td>{rewrite_links_html(c.get("html") or html_lib.escape(c["text"]), "../", valid_slugs)}</td>' for c in row)
                    trs.append(f"<tr>{tds}</tr>")
                blocks_html.append(f'<div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            elif t == "image":
                fn = b["localized_filename"]
                alt = html_lib.escape(b.get("alt", ""))
                cap = b.get("caption") or ""
                cap_html = f"<figcaption>{html_lib.escape(cap)}</figcaption>" if cap else ""
                blocks_html.append(f'<figure><img src="../assets/images/{fn}" alt="{alt}" loading="lazy"/>{cap_html}</figure>')
            elif t == "video":
                fn = b["local_filename"]
                cap_vi = html_lib.escape(b.get("caption_vi", "Video minh họa"))
                desc_vi = html_lib.escape(b.get("description_vi", ""))
                blocks_html.append(f"""
                <div class="video-figure">
                  <video controls playsinline preload="metadata" src="../assets/videos/{fn}"></video>
                  <div class="video-caption-box">
                    <div class="video-caption-title">{cap_vi}</div>
                    <p class="video-caption-desc">{desc_vi}</p>
                  </div>
                </div>""")
            elif t == "bot_grid":
                cards_h = []
                for card in b.get("cards", []):
                    ps = "".join(f'<p>{rewrite_links_html(p.get("html") or html_lib.escape(p["text"]), "../", valid_slugs)}</p>' for p in card.get("paragraphs", []))
                    cards_h.append(f"""
                    <div class="bot-subcard">
                      <div class="bot-subcard-kicker">{html_lib.escape(card.get("kicker", ""))}</div>
                      <h4>{html_lib.escape(card.get("title", ""))}</h4>
                      {ps}
                    </div>""")
                blocks_html.append(f'<div class="bot-grid-box">{"".join(cards_h)}</div>')
            elif t == "bot_banner":
                href = html_lib.escape(b.get("href", "https://x.ai/bot"))
                blocks_html.append(f"""
                <div class="bot-banner">
                  <div>
                    <h4>{html_lib.escape(b.get("title", ""))}</h4>
                    <p>{html_lib.escape(b.get("description", ""))}</p>
                  </div>
                  <a class="btn btn-primary" href="{href}" target="_blank" rel="noopener noreferrer">{html_lib.escape(b.get("cta_text", "Thêm vào Grok Bot"))}</a>
                </div>""")
            elif t == "hr":
                blocks_html.append("<hr/>")

        av_fn = g.get("author_avatar_filename", "")
        av_html = f'<img class="avatar" src="../assets/avatars/{av_fn}" alt="{html_lib.escape(g.get("author_name", ""))}"/>' if av_fn else ""
        author_name = g.get("author_name", "")
        author_line = f'<div class="author-pill">{av_html}<span>Tác giả: <strong>{html_lib.escape(author_name)}</strong></span></div>' if author_name else ""

        prev_slug = order_slugs[pos - 1] if pos > 0 else None
        next_slug = order_slugs[pos + 1] if pos + 1 < len(order_slugs) else None
        nav_cards = []
        if prev_slug:
            pg = guides[prev_slug]
            nav_cards.append(f'<a class="nav-card" href="./{prev_slug}.html"><small>&larr; Bài trước</small><strong>{html_lib.escape(pg["title"])}</strong></a>')
        if next_slug:
            ng = guides[next_slug]
            nav_cards.append(f'<a class="nav-card" href="./{next_slug}.html" style="text-align:right;"><small>Bài tiếp theo &rarr;</small><strong>{html_lib.escape(ng["title"])}</strong></a>')

        toc_block = f"""
        <aside class="toc-aside" aria-label="Mục lục bài viết">
          <div class="toc-title">Mục lục</div>
          <ul class="toc-list">{"".join(toc_items)}</ul>
        </aside>""" if toc_items else "<aside class='toc-aside'><div class='toc-title'>Thông tin</div><p style='font-size:13px;color:var(--text-muted);margin:0;'>Bản dịch đầy đủ từ tài liệu chính thức của xAI.</p></aside>"

        body = f"""
        <div class="container">
          <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="../index.html">Hướng dẫn</a><span>/</span>
            <a href="../categories/{cat_slug}.html">{html_lib.escape(cat_name_vi)}</a><span>/</span>
            <span>{html_lib.escape(g["title"])}</span>
          </nav>

          <div class="article-layout">
            <article>
              <header class="article-header">
                <div class="article-date">{html_lib.escape(g.get("date_display", ""))} · {html_lib.escape(cat_name_vi)}</div>
                <h1>{html_lib.escape(g["title"])}</h1>
                <p class="article-subtitle">{html_lib.escape(g["subtitle"])}</p>
                <div class="article-author-bar">
                  {author_line}
                  <a class="btn" href="{html_lib.escape(g["source_url"])}" target="_blank" rel="noopener noreferrer">Bài gốc tiếng Anh &nearr;</a>
                </div>
              </header>
              <div class="prose">
                {"".join(blocks_html)}
              </div>
              <nav class="article-nav">{"".join(nav_cards)}</nav>
            </article>
            {toc_block}
          </div>
        </div>"""

        (DOCS / "guides" / f"{slug}.html").write_text(
            render_shell(g["title"], g["subtitle"], "../", cat_slug, body),
            encoding="utf-8",
        )


def build_videos_page() -> None:
    rows = []
    for c in CAT_ORDER:
        cm = SITE_META["categories"][c]
        for v in cm.get("watch_videos_vi", []):
            spk = v.get("speaker") or "xAI / Grok Bot Team"
            rows.append(f"""
            <div class="vs-card" id="{v['ep'].lower()}">
              <div class="vs-head">
                <span class="vs-ep">{v['ep']} · {html_lib.escape(cm['name_vi'])}</span>
                <span class="badge">{v['duration']}</span>
              </div>
              <h3>{html_lib.escape(v['title_vi'])}</h3>
              <div class="vs-meta">Diễn giả: {html_lib.escape(spk)}</div>
              <div class="vs-meta">Trạng thái lồng tiếng Việt: <span class="badge">Đã xếp hàng sản xuất (YouTube · TikTok · Facebook Reels)</span></div>
              <div class="hero-actions" style="margin-top:8px;">
                <a class="btn" href="./categories/{c}.html">Xem bài chuyên mục</a>
                <a class="btn" href="{v['src']}" target="_blank" rel="noopener noreferrer">Video gốc tiếng Anh (.webm)</a>
              </div>
            </div>""")

    body = f"""
    <main class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="./index.html">Hướng dẫn</a><span>/</span><span>Series 11 Video Lồng Tiếng Việt</span>
      </nav>
      <section class="hero" style="padding-top:16px;">
        <div class="hero-kicker">11 tập video chuyên sâu (21:07 – 45:58) · Chuẩn đăng YouTube, TikTok &amp; Facebook Reels</div>
        <h1>Series Video Hướng dẫn Grok Bot Lồng Tiếng Việt</h1>
        <p class="lead">Tổng hợp trọn bộ 11 video hướng dẫn chính thức từ các chuyên mục trên x.ai/bot/guides. Mỗi tập đều dưới 60 phút, được đưa vào quy trình lồng tiếng Việt (giọng Đăng Quân, phụ đề tiếng Việt, dựng cả bản ngang 16:9 và dọc 9:16) để phát hành theo lịch trên YouTube (@5phutcongnghevaai), TikTok (@namphut.congnghe) và Facebook Reels.</p>
      </section>
      <section class="section">
        <div class="video-series-grid">{"".join(rows)}</div>
      </section>
    </main>"""

    (DOCS / "videos.html").write_text(
        render_shell("Series 11 Video Lồng Tiếng Việt", "Danh sách 11 tập video Grok Bot lồng tiếng Việt", "./", "videos", body),
        encoding="utf-8",
    )


def build_markdown(guides: dict[str, dict[str, Any]]) -> None:
    valid_slugs = set(guides.keys())
    cats = SITE_META["categories"]

    # 19 individual markdown files
    for meta in SITE_DATA["articles"]:
        slug = meta["slug"]
        g = guides[slug]
        lines = [
            f"# {g['title']}",
            "",
            f"> {g['subtitle']}",
            "",
            f"- **Chuyên mục:** {g['category_name_vi']}",
            f"- **Ngày đăng:** {g.get('date_display', '')}",
        ]
        if g.get("author_name"):
            lines.append(f"- **Tác giả:** {g['author_name']}")
        lines.append(f"- **Nguồn gốc:** {g['source_url']}")
        lines.append("")
        lines.append("---")
        lines.append("")

        for b in g["blocks"]:
            t = b["type"]
            if t == "heading":
                lines.append(f"{'#' * min(max(int(b.get('level', 2)), 2), 4)} {b['text']}")
                lines.append("")
            elif t == "paragraph":
                lines.append(html_inline_to_md(b.get("html") or b["text"], valid_slugs))
                lines.append("")
            elif t == "list":
                for idx, it in enumerate(b.get("items", []), 1):
                    prefix = f"{idx}." if b.get("ordered") else "-"
                    lines.append(f"{prefix} {html_inline_to_md(it.get('html') or it['text'], valid_slugs)}")
                lines.append("")
            elif t == "blockquote":
                q = html_inline_to_md(b.get("html") or b["text"], valid_slugs)
                lines.append("\n".join(f"> {ln}" for ln in q.splitlines()))
                lines.append("")
            elif t == "code":
                lines.append("```text")
                lines.append(b["text"])
                lines.append("```")
                lines.append("")
            elif t == "table":
                hs = [html_inline_to_md(h.get("html") or h["text"], valid_slugs).replace("|", "\\|") for h in b.get("headers", [])]
                if hs:
                    lines.append("| " + " | ".join(hs) + " |")
                    lines.append("| " + " | ".join("---" for _ in hs) + " |")
                for row in b.get("rows", []):
                    cs = [html_inline_to_md(c.get("html") or c["text"], valid_slugs).replace("|", "\\|") for c in row]
                    lines.append("| " + " | ".join(cs) + " |")
                lines.append("")
            elif t == "image":
                alt = b.get("alt", "").replace("]", "\\]")
                lines.append(f"![{alt}](../../docs/assets/images/{b['localized_filename']})")
                if b.get("caption"):
                    lines.append(f"*{b['caption']}*")
                lines.append("")
            elif t == "video":
                lines.append(f"**Video minh họa — {b.get('caption_vi', 'Clip giao diện')}:** [Xem clip (.mp4)](../../docs/assets/videos/{b['local_filename']})")
                if b.get("description_vi"):
                    lines.append(f"> {b['description_vi']}")
                lines.append("")
            elif t == "bot_grid":
                for card in b.get("cards", []):
                    lines.append(f"### {card.get('title', '')} ({card.get('kicker', '')})")
                    for p in card.get("paragraphs", []):
                        lines.append(html_inline_to_md(p.get("html") or p["text"], valid_slugs))
                    lines.append("")
            elif t == "bot_banner":
                lines.append(f"> **[{b.get('title', '')}]({b.get('href', '')})** — {b.get('description', '')} (`{b.get('cta_text', '')}`)")
                lines.append("")
            elif t == "hr":
                lines.append("---")
                lines.append("")

        (MD_DIR / "guides" / f"{slug}.md").write_text("\n".join(lines), encoding="utf-8")

    # markdown/README.md
    md_idx = [
        "# Hướng dẫn Grok Bot (Tiếng Việt — Bộ Markdown)",
        "",
        f"Trang web tương tác (GitHub Pages): [{PAGES_URL}]({PAGES_URL})",
        "",
        "## Mục lục theo 9 chuyên mục",
        "",
    ]
    for cat_raw in SITE_DATA["categories"]:
        cs = cat_raw["slug"]
        cm = cats[cs]
        md_idx.append(f"### {cm['name_vi']}")
        md_idx.append("")
        md_idx.append(cm["description_vi"])
        md_idx.append("")
        for g_slug in cat_raw["guides"]:
            g = guides[g_slug]
            md_idx.append(f"- **[{g['title']}](./guides/{g_slug}.md)** — {g['subtitle']}")
        md_idx.append("")
    (MD_DIR / "README.md").write_text("\n".join(md_idx), encoding="utf-8")


def build_root_readme_and_gitignore(guides: dict[str, dict[str, Any]]) -> None:
    cats = SITE_META["categories"]
    lines = [
        "# Hướng dẫn Grok Bot — Bản chuyển ngữ tiếng Việt toàn phần",
        "",
        "Kho lưu trữ này chuyển ngữ **100% nội dung và hình ảnh** từ bộ hướng dẫn chính thức [x.ai/bot/guides](https://x.ai/bot/guides) sang tiếng Việt:",
        "",
        f"- **Website tiếng Việt (GitHub Pages):** [{PAGES_URL}]({PAGES_URL})",
        "- **Bộ tài liệu Markdown (19 bài):** [markdown/README.md](./markdown/README.md)",
        "- **66/66 hình ảnh Việt hóa:** [docs/assets/images/](./docs/assets/images/) (gồm 14 ảnh bìa Hero, các sơ đồ luồng, thẻ tổng hợp và 40 ảnh chụp giao diện ứng dụng đã Việt hóa)",
        "- **5 clip minh họa UI (không tiếng):** [docs/assets/videos/](./docs/assets/videos/) kèm mô tả tiếng Việt",
        f"- **Series 11 Video Lồng Tiếng Việt (YouTube · TikTok · Facebook Reels):** [{PAGES_URL}videos.html]({PAGES_URL}videos.html)",
        "",
        "## Danh sách 19 bài hướng dẫn theo 9 chuyên mục",
        "",
        "| Chuyên mục | Bài hướng dẫn | Tác giả | Bản Web | Bản Markdown |",
        "| --- | --- | --- | --- | --- |",
    ]
    for cat_raw in SITE_DATA["categories"]:
        cs = cat_raw["slug"]
        cname = cats[cs]["name_vi"]
        for g_slug in cat_raw["guides"]:
            g = guides[g_slug]
            lines.append(
                f"| {cname} | **{g['title']}** | {g.get('author_name', '')} | [Đọc Web]({PAGES_URL}guides/{g_slug}.html) | [Markdown](./markdown/guides/{g_slug}.md) |"
            )

    lines.extend([
        "",
        "## Series 11 Video Chuyên sâu (Lồng tiếng Việt)",
        "",
        "| Tập | Tiêu đề | Diễn giả | Thời lượng | Chuyên mục |",
        "| --- | --- | --- | --- | --- |",
    ])
    for c in CAT_ORDER:
        cm = cats[c]
        for v in cm.get("watch_videos_vi", []):
            lines.append(f"| {v['ep']} | {v['title_vi']} | {v.get('speaker') or 'xAI'} | {v['duration']} | {cm['name_vi']} |")

    (ROOT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (ROOT / ".gitignore").write_text("source/\n__pycache__/\n*.pyc\n.DS_Store\n*.log\n", encoding="utf-8")


def main() -> None:
    guides = load_guides()
    assert len(guides) == 19, f"Expected 19 guides, got {len(guides)}"
    build_index(guides)
    build_categories(guides)
    build_articles(guides)
    build_videos_page()
    build_markdown(guides)
    build_root_readme_and_gitignore(guides)
    print("Built docs/ (index + 9 categories + 19 guides + videos.html) and markdown/ (README + 19 guides) + root README.md.")


if __name__ == "__main__":
    main()
