#!/usr/bin/env python3
"""Build static Vietnamese website in docs/, Markdown bundle in markdown/, search index, credits, and README.md."""

from __future__ import annotations

import html as html_lib
import json
import math
import re
import unicodedata
from functools import lru_cache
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
DEFAULT_OG_IMAGE = "grok-bot-101__01_grok-bot-guides-grok-bot-101-hero-7d861d71.jpg"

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

SVG_ICONS = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "chevron": '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="18" y2="18"/></svg>',
    "up": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m18 15-6-6-6 6"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3v6Z"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 12a4 4 0 1 0 4 4V4a5 5 0 0 0 5 5"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.4 5.4 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5Z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>',
}

CAT_ICONS = {
    "getting-started": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>',
    "design": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19 19 12 22 15 15 22z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18z"/><path d="m2 2 7.586 7.586"/><circle cx="11" cy="11" r="2"/></svg>',
    "product": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "engineering": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>',
    "support": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>',
    "marketing": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>',
    "recruiting": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "sales": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "legal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
}


def load_guides() -> dict[str, dict[str, Any]]:
    """Load all translated Vietnamese guide JSON files indexed by slug."""
    guides = {}
    for p in sorted((CONTENT_VI / "guides").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        guides[d["slug"]] = d
    return guides


def estimate_reading_minutes(guide: dict[str, Any]) -> int:
    """Estimate reading time in minutes at ~200 Vietnamese words per minute."""
    words = len((guide.get("title") or "").split()) + len((guide.get("subtitle") or "").split())
    for b in guide.get("blocks", []):
        t = b.get("type")
        if t in ("heading", "paragraph", "blockquote"):
            words += len((b.get("text") or "").split())
        elif t == "list":
            for it in b.get("items", []):
                words += len((it.get("text") or "").split())
        elif t == "bot_grid":
            for card in b.get("cards", []):
                words += len((card.get("title") or "").split())
                for p in card.get("paragraphs", []):
                    words += len((p.get("text") or "").split())
    return max(2, math.ceil(words / 200))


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
    """Convert inline HTML fragments inside guide blocks into clean Markdown."""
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
    """Readable ASCII anchor for Vietnamese headings (strip diacritics, đ→d)."""
    s = unicodedata.normalize("NFD", text.replace("đ", "d").replace("Đ", "D"))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower()
    base = re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60].strip("-")
    return f"{base or 'muc'}-{idx}"


@lru_cache(maxsize=None)
def image_size(rel_path: str) -> tuple[int, int] | None:
    """Intrinsic pixel size of an image under docs/assets/images (prevents layout shift)."""
    try:
        from PIL import Image
        with Image.open(DOCS / "assets" / "images" / rel_path) as im:
            return im.size
    except Exception:
        return None


def size_attrs(rel_path: str) -> str:
    sz = image_size(rel_path)
    return f' width="{sz[0]}" height="{sz[1]}"' if sz else ""


BRAND_COLOR = "#A63F18"
FAVICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    f'<rect width="64" height="64" rx="16" fill="{BRAND_COLOR}"/>'
    '<rect x="21" y="19" width="7" height="26" rx="3.5" fill="#fff" transform="rotate(-9 24.5 32)"/>'
    '<rect x="36" y="19" width="7" height="26" rx="3.5" fill="#fff" transform="rotate(-9 39.5 32)"/></svg>'
)
WEBP_MIN_BYTES = 150_000  # raster images heavier than this also get a .webp sibling


def build_assets() -> None:
    """Generate favicons, small avatar variants, WebP siblings and video posters (idempotent)."""
    from PIL import Image, ImageDraw
    import subprocess

    (DOCS / "favicon.svg").write_text(FAVICON_SVG, encoding="utf-8")
    big = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, 511, 511), radius=128, fill=BRAND_COLOR)
    for cx in (196, 316):
        bar = Image.new("RGBA", (56, 208), (0, 0, 0, 0))
        ImageDraw.Draw(bar).rounded_rectangle((0, 0, 55, 207), radius=28, fill="#FFFFFF")
        bar = bar.rotate(9, resample=Image.BICUBIC, expand=True)
        big.alpha_composite(bar, (cx - bar.width // 2, 256 - bar.height // 2))
    big.resize((180, 180), Image.LANCZOS).save(DOCS / "apple-touch-icon.png", optimize=True)
    big.resize((32, 32), Image.LANCZOS).save(DOCS / "favicon-32.png", optimize=True)
    big.save(DOCS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    av = DOCS / "assets" / "avatars" / SITE_META["credits"]["avatar_filename"]
    with Image.open(av) as im:
        for px in (48, 112, 224):
            out = av.with_name(f"{av.stem}-{px}.png")
            if not out.exists():
                im.convert("RGBA").resize((px, px), Image.LANCZOS).save(out, optimize=True)

    for img in (DOCS / "assets" / "images").iterdir():
        if img.suffix.lower() not in (".png", ".jpg", ".jpeg", ".gif") or img.stat().st_size < WEBP_MIN_BYTES:
            continue
        out = img.with_suffix(img.suffix + ".webp")
        if out.exists():
            continue
        with Image.open(img) as im:
            if getattr(im, "is_animated", False):
                im.save(out, "WEBP", save_all=True, quality=78, method=6)
            else:
                im.save(out, "WEBP", quality=82, method=6)
        if out.stat().st_size >= img.stat().st_size * 0.9:  # not worth it
            out.unlink()

    thumbs = DOCS / "assets" / "thumbs"
    thumbs.mkdir(exist_ok=True)
    for a in SITE_DATA["articles"]:
        g = json.loads((CONTENT_VI / "guides" / f"{a['slug']}.json").read_text(encoding="utf-8"))
        rel = first_image(g)
        if not rel:
            continue
        stem = Path(rel).stem
        if (thumbs / f"{stem}-800.jpg").exists():
            continue
        with Image.open(DOCS / "assets" / "images" / rel) as im:
            im = im.convert("RGBA")
            flat = Image.new("RGB", im.size, "#FFFFFF")
            flat.paste(im, mask=im.split()[-1])
            flat = flat.resize((800, round(800 * flat.height / flat.width)), Image.LANCZOS)
            flat.save(thumbs / f"{stem}-800.jpg", "JPEG", quality=80, optimize=True, progressive=True)
            flat.save(thumbs / f"{stem}-800.webp", "WEBP", quality=78, method=6)

    for vid in (DOCS / "assets" / "videos").glob("*.mp4"):
        poster = vid.with_suffix(".jpg")
        if not poster.exists():
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "0.5", "-i", str(vid), "-frames:v", "1",
                            "-vf", "scale='min(1280,iw)':-2", "-q:v", "4", str(poster)], check=False)


def meta_desc(text: str, limit: int = 158) -> str:
    """Search-snippet sized description: cut at a word boundary, end with an ellipsis."""
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:·-–— ")
    return cut + "…"


TRANSLATOR_LD = {"@type": "Person", "name": "Lê Ẩn", "url": f"{PAGES_URL}credits.html"}
PUBLISHER_LD = {"@type": "Organization", "name": "Hướng dẫn Grok Bot tiếng Việt", "url": PAGES_URL,
                "logo": {"@type": "ImageObject", "url": f"{PAGES_URL}apple-touch-icon.png"}}


def breadcrumb_ld(*items: tuple[str, str]) -> dict[str, Any]:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": f"{PAGES_URL}{path}"}
        for i, (name, path) in enumerate(items)]}


def avatar_src(prefix: str, px: int) -> str:
    """Pre-sized translator avatar (2x the CSS size) instead of the 512px original."""
    stem = Path(SITE_META["credits"]["avatar_filename"]).stem
    return f"{prefix}assets/avatars/{stem}-{px}.png"


def picture(rel: str, prefix: str, alt: str, *, cls: str = "", lazy: bool = True) -> str:
    """<img> for docs/assets/images/<rel>, wrapped in <picture> with a WebP source when one exists."""
    attrs = f' class="{cls}"' if cls else ""
    loading = ' loading="lazy"' if lazy else ""
    img = f'<img{attrs} src="{prefix}assets/images/{rel}" alt="{alt}"{size_attrs(rel)}{loading} decoding="async"/>'
    if (DOCS / "assets" / "images" / f"{rel}.webp").exists():
        return f'<picture><source type="image/webp" srcset="{prefix}assets/images/{rel}.webp"/>{img}</picture>'
    return img


def card_thumb(rel: str, prefix: str, *, lazy: bool = True) -> str:
    """800px card thumbnail (JPEG + WebP) instead of the full-size article image."""
    stem = Path(rel).stem
    jpg = DOCS / "assets" / "thumbs" / f"{stem}-800.jpg"
    if not jpg.exists():
        return picture(rel, prefix, "", cls="guide-thumb", lazy=lazy)
    loading = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<picture><source type="image/webp" srcset="{prefix}assets/thumbs/{stem}-800.webp"/>'
            f'<img class="guide-thumb" src="{prefix}assets/thumbs/{stem}-800.jpg" alt=""{file_size_attrs(jpg)}{loading} decoding="async"/></picture>')


def file_size_attrs(path: Path) -> str:
    try:
        from PIL import Image
        with Image.open(path) as im:
            return f' width="{im.size[0]}" height="{im.size[1]}"'
    except Exception:
        return ""


def first_image(g: dict[str, Any]) -> str:
    return next((b["localized_filename"] for b in g["blocks"] if b["type"] == "image"), "")


def render_shell(
    title: str,
    description: str,
    prefix: str,
    active_nav: str,
    body_html: str,
    *,
    is_article: bool = False,
    og_image: str = "",
    page_path: str = "",
    json_ld: list[dict[str, Any]] | None = None,
    doc_title: str = "",
) -> str:
    """Wrap page content in the shared responsive navigation, search palette, CTA, and footer."""
    cats = SITE_META["categories"]
    cat_counts = {x["slug"]: len(x["guides"]) for x in SITE_DATA["categories"]}

    dropdown_items = []
    drawer_cats = []
    for c in CAT_ORDER:
        cm = cats[c]
        cls = "active" if active_nav == c else ""
        cnt = cat_counts.get(c, 0)
        dropdown_items.append(
            f'<a class="dropdown-item {cls}" href="{prefix}categories/{c}.html">'
            f'<span class="dropdown-item-label"><span class="cat-dot" data-cat-accent="{c}"></span>{html_lib.escape(cm["name_vi"])}</span>'
            f'<span class="badge">{cnt}</span></a>'
        )
        drawer_cats.append(
            f'<a class="{cls}" href="{prefix}categories/{c}.html">'
            f'<span class="cat-dot" data-cat-accent="{c}"></span>{html_lib.escape(cm["name_vi"])}</a>'
        )

    cat_active = "active" if active_nav in CAT_ORDER else ""
    progress_el = '<div id="reading-progress" class="reading-progress" aria-hidden="true"></div>' if is_article else ""

    description = meta_desc(description)
    ld_html = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (json_ld or [])
    )
    if "<main" in body_html:
        body_html = body_html.replace("<main", '<main id="main"', 1)
    else:
        body_html = f'<main id="main">{body_html}</main>'
    return f"""<!DOCTYPE html>
<html lang="vi" data-theme="light" data-root-prefix="{prefix}">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{html_lib.escape(doc_title or title)} · Hướng dẫn Grok Bot</title>
  <link rel="canonical" href="{PAGES_URL}{page_path}"/>
  <link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml"/>
  <link rel="icon" href="{prefix}favicon-32.png" type="image/png" sizes="32x32"/>
  <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png"/>
  <meta name="description" content="{html_lib.escape(description)}"/>
  <meta name="theme-color" content="#FAF9F6"/>
  <meta property="og:type" content="{"article" if is_article else "website"}"/>
  <meta property="og:locale" content="vi_VN"/>
  <meta property="og:site_name" content="Hướng dẫn Grok Bot tiếng Việt"/>
  <meta property="og:title" content="{html_lib.escape(title)}"/>
  <meta property="og:description" content="{html_lib.escape(description)}"/>
  <meta property="og:url" content="{PAGES_URL}{page_path}"/>
  <meta property="og:image" content="{PAGES_URL}assets/images/{og_image or DEFAULT_OG_IMAGE}"/>
  <meta name="twitter:card" content="summary_large_image"/>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;650;700;800&family=Literata:opsz,wght@7..72,400;7..72,600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet"/>
  <script>(function(){{var d=document.documentElement;try{{var t=localStorage.getItem('gb-theme-v2');if(t==='dark'||t==='light')d.setAttribute('data-theme',t);var r=JSON.parse(localStorage.getItem('gb-reader-v1')||'{{}}');if(r.font==='serif')d.setAttribute('data-reader-font','serif');if(typeof r.step==='number')d.style.setProperty('--reader-delta',(r.step*1.5)+'px');}}catch(e){{}}}})();</script>
  <link rel="stylesheet" href="{prefix}assets/css/style.css"/>
  {ld_html}
</head>
<body>
  <a class="skip-link" href="#main">Bỏ qua, đến nội dung chính</a>
  {progress_el}
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{prefix}index.html">
        <span class="brand-mark" aria-hidden="true"><i></i><i></i></span>
        <span>Hướng dẫn Grok Bot</span>
      </a>
      <nav class="nav-links" aria-label="Điều hướng chính">
        <a class="nav-link {"active" if active_nav == "index" else ""}" href="{prefix}index.html">Trang chủ</a>
        <div class="nav-dropdown" data-cat-dropdown>
          <button class="nav-link {cat_active}" type="button" data-cat-trigger aria-expanded="false">Chuyên mục {SVG_ICONS["chevron"]}</button>
          <div class="nav-dropdown-menu" role="menu">{"".join(dropdown_items)}</div>
        </div>
        <a class="nav-link {"active" if active_nav == "videos" else ""}" href="{prefix}videos.html">Series Video</a>
        <a class="nav-link {"active" if active_nav == "credits" else ""}" href="{prefix}credits.html">Ghi công</a>
      </nav>
      <div class="header-actions">
        <button class="icon-btn" type="button" data-open-search aria-label="Tìm kiếm nhanh">
          {SVG_ICONS["search"]}<span class="search-trigger-label">Tìm</span><span class="kbd">⌘K</span>
        </button>
        <button class="icon-btn" type="button" data-theme-toggle aria-label="Chuyển giao diện Sáng/Tối"></button>
        <a class="icon-btn" href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer" aria-label="Kho GitHub">
          {SVG_ICONS["github"]}<span class="github-label">GitHub</span>
        </a>
        <button class="icon-btn mobile-menu-btn" type="button" data-mobile-toggle aria-expanded="false" aria-label="Mở menu điều hướng">
          {SVG_ICONS["menu"]}
        </button>
      </div>
    </div>
    <div class="mobile-drawer" data-mobile-drawer>
      <div class="mobile-drawer-links">
        <a class="{"active" if active_nav == "index" else ""}" href="{prefix}index.html">Trang chủ</a>
        <a class="{"active" if active_nav == "videos" else ""}" href="{prefix}videos.html">Series Video</a>
        <a class="{"active" if active_nav == "credits" else ""}" href="{prefix}credits.html">Ghi công · Lê Ẩn</a>
        {"".join(drawer_cats)}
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
      <div class="footer-credit">
        <span>Bản chuyển ngữ tiếng Việt toàn phần từ <a href="https://x.ai/bot/guides" target="_blank" rel="noopener noreferrer" style="text-decoration:underline;">x.ai/bot/guides</a> ·</span>
        <a class="footer-credit" href="{prefix}credits.html"><img class="credits-avatar-xs" src="{avatar_src(prefix, 48)}" alt="{html_lib.escape(SITE_META['credits']['author_name'])}" width="22" height="22"/><span>Thực hiện bởi <strong>{html_lib.escape(SITE_META['credits']['author_name'])}</strong> (5 Phút Công Nghệ &amp; AI)</span></a>
      </div>
      <div class="footer-links">
        <a href="{prefix}credits.html">Ghi công &amp; Kênh chính thức</a>
        <a href="{prefix}videos.html">Series Video</a>
        <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer">anlvdt/grok-bot-guides-vi</a>
      </div>
    </div>
  </footer>

  <button id="back-to-top" class="back-to-top" type="button" aria-label="Cuộn lên đầu trang">{SVG_ICONS["up"]}</button>

  <div id="cmd-palette" class="cmd-palette" aria-hidden="true" role="dialog" aria-label="Tìm kiếm nhanh">
    <div class="cmd-dialog">
      <div class="cmd-input-row">
        {SVG_ICONS["search"]}
        <input id="cmd-input" type="search" placeholder="Tìm nhanh 19 bài hướng dẫn, 9 chuyên mục, 11 video hoặc ghi công..." autocomplete="off"/>
        <span class="kbd">ESC</span>
      </div>
      <div id="cmd-results" class="cmd-results"></div>
    </div>
  </div>

  <div id="lightbox" class="lightbox" aria-hidden="true">
    <button class="lightbox-close" type="button" aria-label="Đóng ảnh">&times;</button>
    <img alt=""/>
    <div class="lightbox-caption"></div>
  </div>
  <script src="{prefix}assets/js/main.js"></script>
</body>
</html>"""


def render_video_card(v: dict[str, Any], cat_slug: str, cat_name_vi: str, prefix: str, *, include_category_link: bool) -> str:
    """Render a consistent episode card for both category pages and videos.html."""
    spk = v.get("speaker") or "xAI / Grok Bot Team"
    st = v.get("dub_status", "queued")
    sched = v.get("scheduled_display", "")
    yt = v.get("youtube_url")
    if st == "scheduled" and yt:
        status_cls = "scheduled"
        status_label = f"Đã lên lịch YouTube · {sched}" if sched else "Đã lên lịch YouTube"
        watch_btn = f'<a class="btn btn-primary btn-sm" href="{html_lib.escape(yt)}" target="_blank" rel="noopener noreferrer">Xem / Đặt nhắc YouTube &nearr;</a>'
    elif st == "in_progress":
        status_cls = "progress"
        status_label = f"Đang sản xuất · Dự kiến {sched}" if sched else "Đang sản xuất lồng tiếng Việt"
        watch_btn = ""
    else:
        status_cls = ""
        status_label = f"Đã xếp hàng · Dự kiến {sched}" if sched else "Đã xếp hàng sản xuất"
        watch_btn = ""

    ep_id = v["ep"].lower()
    thumb_html = ""
    if (DOCS / "assets" / "video-covers" / f"{ep_id}.jpg").exists():
        cover = f"{prefix}assets/video-covers/{ep_id}"
        img = (f'<img src="{cover}.jpg" srcset="{cover}-480.jpg 480w, {cover}.jpg 960w" '
               f'sizes="(max-width: 600px) 92vw, 400px" width="960" height="540" loading="lazy" alt="Ảnh bìa {v["ep"]}: {html_lib.escape(v["title_vi"])}"/>')
        dur = f'<span class="vs-thumb-dur">{v["duration"]}</span>'
        if st == "scheduled" and yt:
            thumb_html = (f'<a class="vs-thumb is-playable" href="{html_lib.escape(yt)}" target="_blank" rel="noopener noreferrer" '
                          f'aria-label="Xem {v["ep"]} trên YouTube">{img}<span class="vs-play" aria-hidden="true">{SVG_ICONS["play"]}<span>Xem trên YouTube</span></span>{dur}</a>')
        else:
            soon = "Đang sản xuất" if st == "in_progress" else "Sắp ra mắt"
            thumb_html = f'<div class="vs-thumb">{img}<span class="vs-thumb-soon">{soon}</span>{dur}</div>'

    cat_btn = f'<a class="btn btn-sm" href="{prefix}categories/{cat_slug}.html">Xem chuyên mục</a>' if include_category_link else f'<a class="btn btn-sm" href="{prefix}videos.html#{v["ep"].lower()}">Lịch Series Video</a>'
    return f"""
    <div class="vs-card" id="{v['ep'].lower()}">
      {thumb_html}
      <div class="vs-head">
        <span class="vs-ep"><span class="cat-dot" data-cat-accent="{cat_slug}"></span>{v['ep']} · {html_lib.escape(cat_name_vi)}</span>
        {"" if thumb_html else f'<span class="badge">{v["duration"]}</span>'}
      </div>
      <h3>{html_lib.escape(v['title_vi'])}</h3>
      <div class="vs-meta">Diễn giả: <strong>{html_lib.escape(spk)}</strong></div>
      <div class="status-pill {status_cls}">{html_lib.escape(status_label)}</div>
      <div class="vs-actions">
        {watch_btn}
        {cat_btn}
        <a class="btn btn-sm" href="{v['src']}" target="_blank" rel="noopener noreferrer">Video gốc (.webm)</a>
      </div>
    </div>"""


def build_index(guides: dict[str, dict[str, Any]]) -> None:
    cats = SITE_META["categories"]
    cat_counts = {x["slug"]: len(x["guides"]) for x in SITE_DATA["categories"]}

    # Featured 5 (first spans 2 columns as horizontal bento hero)
    featured_cards = []
    for idx, slug in enumerate(SITE_META["featured_slugs"]):
        g = guides[slug]
        first_img = first_image(g)
        thumb_html = card_thumb(first_img, "./") if first_img else ""
        mins = estimate_reading_minutes(g)
        hero_cls = " featured-hero" if idx == 0 else ""
        featured_cards.append(f"""
        <a class="guide-card{hero_cls}" href="./guides/{slug}.html" data-slug="{slug}">
          {thumb_html}
          <div class="guide-card-body">
            <div class="guide-meta-row">
              <span class="badge"><span class="cat-dot" data-cat-accent="{g['category_slug']}"></span>{html_lib.escape(g["category_name_vi"])}</span>
              <span>{html_lib.escape(g.get("date_display", ""))}</span>
            </div>
            <h3>{html_lib.escape(g["title"])}</h3>
            <p>{html_lib.escape(g["subtitle"])}</p>
            <div class="guide-card-foot">
              <span>{html_lib.escape(g.get("author_name") or "xAI Team")}</span>
              <span class="reading-time">{mins} phút đọc</span>
            </div>
          </div>
        </a>""")

    # Categories grid (perfect 3x3 with semantic icon badges)
    cat_cards = []
    for c in CAT_ORDER:
        cm = cats[c]
        c_icon = CAT_ICONS.get(c, "")
        cat_cards.append(f"""
        <a class="cat-card" data-cat-accent="{c}" href="./categories/{c}.html">
          <div class="cat-card-top">
            <div class="cat-title-wrap"><span class="cat-icon-badge" data-cat-accent="{c}">{c_icon}</span><h3>{html_lib.escape(cm["name_vi"])}</h3></div>
            <span class="badge">{cat_counts.get(c, 0)} bài</span>
          </div>
          <p>{html_lib.escape(cm["description_vi"])}</p>
        </a>""")

    # All 19 guides
    filter_pills = ['<button class="filter-pill active" type="button" data-filter="all">Tất cả (19)</button>']
    for c in CAT_ORDER:
        filter_pills.append(
            f'<button class="filter-pill" type="button" data-filter="{c}">'
            f'<span class="cat-dot" data-cat-accent="{c}"></span>{html_lib.escape(cats[c]["name_vi"])}</button>'
        )

    all_cards = []
    for meta in SITE_DATA["articles"]:
        slug = meta["slug"]
        g = guides[slug]
        mins = estimate_reading_minutes(g)
        search_blob = f"{g['title']} {g['subtitle']} {g['category_name_vi']} {g.get('author_name', '')}"
        all_cards.append(f"""
        <a class="guide-card guide-card--compact" href="./guides/{slug}.html" data-slug="{slug}" data-guide-card data-cat="{g['category_slug']}" data-search="{html_lib.escape(search_blob)}">
          <div class="guide-card-body">
            <div class="guide-meta-row">
              <span class="badge"><span class="cat-dot" data-cat-accent="{g['category_slug']}"></span>{html_lib.escape(g["category_name_vi"])}</span>
              <span class="reading-time">{mins} phút đọc</span>
            </div>
            <h3>{html_lib.escape(g["title"])}</h3>
            <p>{html_lib.escape(g["subtitle"])}</p>
            <div class="guide-card-foot">
              <span>{html_lib.escape(g.get("author_name") or "xAI Team")}</span>
              <span>{html_lib.escape(g.get("date_display", ""))}</span>
            </div>
          </div>
        </a>""")

    cred = SITE_META["credits"]
    role_chips = "".join(
        f'<a class="path-chip" data-cat-accent="{r_slug}" href="./categories/{r_slug}.html"><span class="cat-dot" data-cat-accent="{r_slug}"></span>{html_lib.escape(cats[r_slug]["name_vi"])}</a>'
        for r_slug in ("engineering", "product", "marketing", "sales", "support", "design")
    )
    body = f"""
    <main class="container">
      <section class="hero home-hero">
        <div class="hero-kicker"><span class="hero-kicker-dot" aria-hidden="true"></span>Chuyển ngữ tiếng Việt 100% từ x.ai/bot/guides · Học qua bài viết &amp; 11 video thực chiến</div>
        <h1>{html_lib.escape(SITE_META["site"]["title"])}</h1>
        <p class="lead">{html_lib.escape(SITE_META["site"]["hero_description"])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#learning-path">Bắt đầu lộ trình 3 bước</a>
          <a class="btn" href="#all-guides">Tất cả 19 bài</a>
          <a class="btn" href="./videos.html">11 video lồng tiếng</a>
        </div>
        <a class="resume-card" data-resume hidden href="#">
          <span class="resume-kicker">Tiếp tục học</span>
          <strong data-resume-title></strong>
          <span class="resume-bar" aria-hidden="true"><i data-resume-bar></i></span>
        </a>
        <div class="stats-strip">
          <div class="stat-cell"><div class="stat-val">19</div><div class="stat-lbl">Bài hướng dẫn đầy đủ</div></div>
          <div class="stat-cell"><div class="stat-val">9</div><div class="stat-lbl">Chuyên mục vai trò</div></div>
          <div class="stat-cell"><div class="stat-val">66</div><div class="stat-lbl">Hình ảnh đã Việt hóa</div></div>
          <div class="stat-cell"><div class="stat-val">11</div><div class="stat-lbl">Tập video lồng tiếng Việt</div></div>
        </div>
      </section>

      <section class="section" id="learning-path">
        <div class="learning-path-shell">
          <div class="section-head">
            <h2>Lộ trình học nhanh Grok Bot</h2>
            <span class="section-sub">3 bước từ nhập môn đến thực chiến theo đúng công việc của bạn</span>
          </div>
          <div class="learn-progress" data-learn-progress data-total="{len(SITE_DATA['articles'])}">
            <div class="learn-progress-top">
              <span data-learn-count>Chưa học bài nào. Bắt đầu với Grok Bot 101 nhé!</span>
              <span class="learn-progress-pct" data-learn-pct>0%</span>
            </div>
            <div class="learn-progress-track" aria-hidden="true"><i data-learn-fill></i></div>
          </div>
          <div class="path-grid">
            <div class="path-step" data-cat-accent="getting-started">
              <div class="path-step-head">
                <span class="path-step-num">Bước 01</span>
                <span class="badge">15 phút · Nhập môn</span>
              </div>
              <h3>Hiểu Grok Bot &amp; tự tạo bot đầu tiên</h3>
              <p>Nắm vững khái niệm máy tính cho bot, cấu trúc prompt 3 phần và cách chuỗi nhiều bot phối hợp tự động.</p>
              <div class="path-links">
                <a class="path-link" href="./guides/grok-bot-101.html"><span>Đọc Grok Bot 101</span>{SVG_ICONS["arrow"]}</a>
                <a class="path-link" href="./guides/templates-for-grok-bot.html"><span>10 mẫu Bot sẵn dùng</span>{SVG_ICONS["arrow"]}</a>
              </div>
            </div>

            <div class="path-step" data-cat-accent="engineering">
              <div class="path-step-head">
                <span class="path-step-num">Bước 02</span>
                <span class="badge">15 phút · Theo vai trò</span>
              </div>
              <h3>Áp dụng đúng quy trình cho nghề của bạn</h3>
              <p>Chọn ngay lĩnh vực của bạn để đọc case study thực tế, prompt mẫu và các bot gợi ý từ đội ngũ xAI.</p>
              <div class="path-chip-group">
                {role_chips}
              </div>
            </div>

            <div class="path-step" data-cat-accent="product">
              <div class="path-step-head">
                <span class="path-step-num">Bước 03</span>
                <span class="badge">11 tập · Thực chiến</span>
              </div>
              <h3>Học qua Series 11 Video Lồng Tiếng Việt</h3>
              <p>Xem trực tiếp từng thao tác màn hình thực tế với thuyết minh tiếng Việt (giọng Đăng Quân) và phụ đề chi tiết.</p>
              <div class="path-links">
                <a class="path-link" href="./videos.html"><span>Mở danh sách 11 video</span>{SVG_ICONS["arrow"]}</a>
                <a class="path-link" href="./videos.html#g01"><span>Xem tập G01: Grok Bot 101</span>{SVG_ICONS["arrow"]}</a>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="section-head">
          <h2>{html_lib.escape(SITE_META["site"]["categories_heading"])}</h2>
          <span class="section-sub">Bấm vào chuyên mục để xem bài viết, video &amp; bot gợi ý</span>
        </div>
        <div class="cat-grid">{"".join(cat_cards)}</div>
      </section>

      <section class="section">
        <div class="section-head">
          <h2>{html_lib.escape(SITE_META["site"]["featured_heading"])}</h2>
          <span class="section-sub">5 bài tiêu biểu minh họa cách đội ngũ xAI làm việc cùng bot</span>
        </div>
        <div class="featured-grid">{"".join(featured_cards)}</div>
      </section>

      <section class="section" id="all-guides">
        <div class="section-head">
          <h2>{html_lib.escape(SITE_META["site"]["all_guides_heading"])}</h2>
          <span id="filter-status" class="filter-status">Hiển thị 19 / 19 hướng dẫn</span>
        </div>
        <div class="filter-controls">
          <div class="search-box">
            {SVG_ICONS["search"]}
            <input id="guide-search" type="search" placeholder="{html_lib.escape(SITE_META["site"]["search_placeholder"])}" aria-label="Tìm kiếm hướng dẫn"/>
          </div>
          <button class="btn btn-sm" type="button" data-open-search>Tìm nhanh toàn trang (⌘K)</button>
        </div>
        <div class="filter-bar">
          <div class="pill-group">{"".join(filter_pills)}</div>
        </div>
        <div class="guides-grid">{"".join(all_cards)}</div>
        <div id="filter-empty" class="empty-state">
          <p>Không tìm thấy bài hướng dẫn nào khớp với bộ lọc hiện tại.</p>
          <button id="filter-reset" class="btn btn-primary btn-sm" type="button">Xóa bộ lọc</button>
        </div>
      </section>

      <section class="section" style="padding-top:10px;">
        <div class="attribution-strip">
          <div class="attribution-left">
            <img class="credits-avatar-sm" src="{avatar_src("./", 112)}" alt="{html_lib.escape(cred['author_name'])}" width="52" height="52"/>
            <div>
              <strong>Dự án chuyển ngữ &amp; lồng tiếng bởi {html_lib.escape(cred["author_name"])} ({html_lib.escape(cred["author_handle"])})</strong>
              <span>{html_lib.escape(cred["subtitle"])}</span>
            </div>
          </div>
          <a class="btn" href="./credits.html">Xem trang Ghi công &amp; Kênh chính thức &rarr;</a>
        </div>
      </section>
    </main>"""

    (DOCS / "index.html").write_text(
        render_shell("Trang chủ",
                     "19 bài hướng dẫn Grok Bot chính thức của xAI, chuyển ngữ tiếng Việt đầy đủ: lộ trình học 3 bước, "
                     "66 hình minh họa Việt hóa và 11 video lồng tiếng.",
                     "./", "index", body, doc_title="Hướng dẫn Grok Bot tiếng Việt", json_ld=[{
                         "@context": "https://schema.org", "@type": "WebSite", "name": "Hướng dẫn Grok Bot tiếng Việt",
                         "url": PAGES_URL, "inLanguage": "vi", "publisher": PUBLISHER_LD}]),
        encoding="utf-8",
    )


def build_categories(guides: dict[str, dict[str, Any]]) -> None:
    for cat_raw in SITE_DATA["categories"]:
        slug = cat_raw["slug"]
        cm = SITE_META["categories"][slug]

        guide_cards = []
        for card_idx, g_slug in enumerate(cat_raw["guides"]):
            g = guides[g_slug]
            mins = estimate_reading_minutes(g)
            first_img = first_image(g)
            # the first row of cards sits in the first screen: load those thumbnails immediately
            thumb_html = card_thumb(first_img, "../", lazy=card_idx >= 2) if first_img else ""
            guide_cards.append(f"""
            <a class="guide-card" href="../guides/{g_slug}.html" data-slug="{g_slug}">
              {thumb_html}
              <div class="guide-card-body">
                <div class="guide-meta-row">
                  <span class="badge"><span class="cat-dot" data-cat-accent="{slug}"></span>{html_lib.escape(g["category_name_vi"])}</span>
                  <span>{html_lib.escape(g.get("date_display", ""))}</span>
                </div>
                <h3>{html_lib.escape(g["title"])}</h3>
                <p>{html_lib.escape(g["subtitle"])}</p>
                <div class="guide-card-foot">
                  <span>{html_lib.escape(g.get("author_name") or "xAI Team")}</span>
                  <span class="reading-time">{mins} phút đọc</span>
                </div>
              </div>
            </a>""")

        watch_html = ""
        if cm.get("watch_videos_vi"):
            vcards = [render_video_card(v, slug, cm["name_vi"], "../", include_category_link=False) for v in cm["watch_videos_vi"]]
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
                av_img = f'<img class="avatar" src="../assets/avatars/{av}" alt="{html_lib.escape(b["creatorName"])}"{file_size_attrs(DOCS / "assets" / "avatars" / av)} loading="lazy"/>' if av else ""
                bcards.append(f"""
                <a class="bot-item" href="https://x.ai/bot/{b['id']}" target="_blank" rel="noopener noreferrer">
                  <div class="bot-item-head">
                    {av_img}
                    <div>
                      <h3>{html_lib.escape(b["name"])}</h3>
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
            <div class="hero-kicker"><span class="cat-dot" data-cat-accent="{slug}"></span>Chuyên mục · {len(cat_raw["guides"])} bài hướng dẫn</div>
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
            render_shell(cm["title_vi"], cm["description_vi"], "../", slug, body,
                         doc_title=f"Chuyên mục {cm['name_vi']}",
                         json_ld=[breadcrumb_ld(("Hướng dẫn", "index.html"), (cm["name_vi"], f"categories/{slug}.html"))],
                         og_image=first_image(guides[cat_raw["guides"][0]]) if cat_raw["guides"] else "",
                         page_path=f"categories/{slug}.html"),
            encoding="utf-8",
        )


def build_articles(guides: dict[str, dict[str, Any]]) -> None:
    valid_slugs = set(guides.keys())
    order_slugs = [a["slug"] for a in SITE_DATA["articles"]]

    for pos, slug in enumerate(order_slugs):
        g = guides[slug]
        cat_slug = g["category_slug"]
        cat_name_vi = g["category_name_vi"]
        mins = estimate_reading_minutes(g)

        toc_items = []
        blocks_html = []
        h_idx = 0
        image_seen = False  # first article image is the LCP candidate: load it eagerly
        for b in g["blocks"]:
            t = b["type"]
            if t == "heading":
                h_idx += 1
                lvl = min(max(int(b.get("level", 2)), 2), 4)
                hid = slugify_heading(b["text"], h_idx)
                blocks_html.append(f'<h{lvl} id="{hid}">{html_lib.escape(b["text"])}<a class="h-anchor" href="#{hid}" aria-label="Liên kết tới mục này">#</a></h{lvl}>')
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
                first_fig_done = image_seen
                image_seen = True
                alt = html_lib.escape(b.get("alt", ""))
                cap = b.get("caption") or ""
                cap_html = f"<figcaption>{html_lib.escape(cap)}</figcaption>" if cap else ""
                blocks_html.append(f'<figure>{picture(fn, "../", alt, lazy=first_fig_done)}{cap_html}</figure>')
            elif t == "video":
                fn = b["local_filename"]
                cap_vi = html_lib.escape(b.get("caption_vi", "Video minh họa"))
                desc_vi = html_lib.escape(b.get("description_vi", ""))
                blocks_html.append(f"""
                <div class="video-figure">
                  <video controls playsinline preload="none" poster="../assets/videos/{Path(fn).stem}.jpg"{file_size_attrs(DOCS / "assets" / "videos" / (Path(fn).stem + ".jpg"))} src="../assets/videos/{fn}"></video>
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
                      <h3>{html_lib.escape(card.get("title", ""))}</h3>
                      {ps}
                    </div>""")
                blocks_html.append(f'<div class="bot-grid-box">{"".join(cards_h)}</div>')
            elif t == "bot_banner":
                href = html_lib.escape(b.get("href", "https://x.ai/bot"))
                blocks_html.append(f"""
                <div class="bot-banner">
                  <div>
                    <strong class="bot-banner-title">{html_lib.escape(b.get("title", ""))}</strong>
                    <p>{html_lib.escape(b.get("description", ""))}</p>
                  </div>
                  <a class="btn btn-primary" href="{href}" target="_blank" rel="noopener noreferrer">{html_lib.escape(b.get("cta_text", "Thêm vào Grok Bot"))}</a>
                </div>""")
            elif t == "hr":
                blocks_html.append("<hr/>")

        av_fn = g.get("author_avatar_filename", "")
        av_html = f'<img class="avatar" src="../assets/avatars/{av_fn}" alt="{html_lib.escape(g.get("author_name", ""))}"{file_size_attrs(DOCS / "assets" / "avatars" / av_fn)}/>' if av_fn else ""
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

        toc_html_inner = f'<ul class="toc-list">{"".join(toc_items)}</ul>'
        mobile_toc = f'<details class="mobile-toc"><summary>Mục lục bài viết ({len(toc_items)} mục)</summary>{toc_html_inner}</details>' if toc_items else ""
        toc_block = f"""
        <aside class="toc-aside" aria-label="Mục lục bài viết">
          <div class="toc-title">Mục lục</div>
          {toc_html_inner}
        </aside>""" if toc_items else "<aside class='toc-aside'><div class='toc-title'>Thông tin</div><p style='font-size:13px;color:var(--text-muted);margin:0;'>Bản dịch đầy đủ từ tài liệu chính thức của xAI.</p></aside>"

        body = f"""
        <div class="container">
          <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="../index.html">Hướng dẫn</a><span>/</span>
            <a href="../categories/{cat_slug}.html">{html_lib.escape(cat_name_vi)}</a><span>/</span>
            <span>{html_lib.escape(g["title"])}</span>
          </nav>

          <div class="article-layout">
            <article data-article-slug="{slug}">
              <header class="article-header">
                <div class="article-date">
                  <span class="badge"><span class="cat-dot" data-cat-accent="{cat_slug}"></span>{html_lib.escape(cat_name_vi)}</span>
                  <span>{html_lib.escape(g.get("date_display", ""))}</span>
                  <span>·</span>
                  <span class="reading-time">{mins} phút đọc</span>
                </div>
                <h1>{html_lib.escape(g["title"])}</h1>
                <p class="article-subtitle">{html_lib.escape(g["subtitle"])}</p>
                <div class="article-author-bar">
                  {author_line}
                  <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
                    <div class="reader-tools" role="group" aria-label="Tùy chỉnh cách đọc">
                      <button type="button" data-reader-size="-1" aria-label="Giảm cỡ chữ">A−</button>
                      <button type="button" data-reader-size="1" aria-label="Tăng cỡ chữ">A+</button>
                      <span class="reader-sep" aria-hidden="true"></span>
                      <button type="button" data-reader-font-toggle aria-pressed="false" title="Đổi sang font có chân, dễ đọc bài dài">Có chân</button>
                    </div>
                    <a class="btn btn-sm translator-pill" href="../credits.html"><img class="credits-avatar-xs" src="{avatar_src("../", 48)}" alt="{html_lib.escape(SITE_META['credits']['author_name'])}" width="22" height="22"/><span>Bản dịch: {html_lib.escape(SITE_META['credits']['author_name'])}</span></a>
                    <a class="btn btn-sm" href="{html_lib.escape(g["source_url"])}" target="_blank" rel="noopener noreferrer">Bài gốc tiếng Anh &nearr;</a>
                  </div>
                </div>
              </header>
              {mobile_toc}
              <div class="prose">
                {"".join(blocks_html)}
              </div>
              <div class="learn-box" data-learn-box hidden>
                <div class="learn-box-text">
                  <strong data-learn-title>Đọc xong bài này?</strong>
                  <span data-learn-sub>Đánh dấu để theo dõi tiến độ học trên thiết bị này.</span>
                </div>
                <button class="btn btn-primary btn-sm" type="button" data-learn-toggle>Đánh dấu đã học</button>
              </div>
              <nav class="article-nav">{"".join(nav_cards)}</nav>
            </article>
            {toc_block}
          </div>
        </div>"""

        (DOCS / "guides" / f"{slug}.html").write_text(
            render_shell(g["title"], g["subtitle"], "../", cat_slug, body, is_article=True,
                         og_image=first_image(g), page_path=f"guides/{slug}.html", json_ld=[
                             {"@context": "https://schema.org", "@type": "Article", "headline": g["title"],
                              "description": meta_desc(g["subtitle"]), "inLanguage": "vi",
                              "image": [f"{PAGES_URL}assets/images/{first_image(g)}"] if first_image(g) else [],
                              "datePublished": g.get("date_iso", ""),
                              "author": {"@type": "Person", "name": g.get("author_name") or "xAI"},
                              "translator": TRANSLATOR_LD, "publisher": PUBLISHER_LD,
                              "isBasedOn": g["source_url"],
                              "mainEntityOfPage": f"{PAGES_URL}guides/{slug}.html"},
                             breadcrumb_ld(("Hướng dẫn", "index.html"), (cat_name_vi, f"categories/{cat_slug}.html"),
                                           (g["title"], f"guides/{slug}.html"))]),
            encoding="utf-8",
        )


def build_videos_page() -> None:
    rows = []
    scheduled_cnt = 0
    total_cnt = 0
    for c in CAT_ORDER:
        cm = SITE_META["categories"][c]
        for v in cm.get("watch_videos_vi", []):
            total_cnt += 1
            if v.get("dub_status") == "scheduled":
                scheduled_cnt += 1
            rows.append(render_video_card(v, c, cm["name_vi"], "./", include_category_link=True))

    body = f"""
    <main class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="./index.html">Hướng dẫn</a><span>/</span><span>Series {total_cnt} Video Lồng Tiếng Việt</span>
      </nav>
      <section class="hero" style="padding-top:16px;">
        <div class="hero-kicker"><span class="hero-kicker-dot" aria-hidden="true"></span>{scheduled_cnt}/{total_cnt} tập đã lên lịch YouTube · Bản ngang 16:9 &amp; dọc 9:16</div>
        <h1>Series Video Hướng dẫn Grok Bot Lồng Tiếng Việt</h1>
        <p class="lead">Trọn bộ {total_cnt} video hướng dẫn chính thức từ x.ai/bot/guides, lồng tiếng Việt bởi Lê Ẩn.<span class="lead-more"> Giọng Đăng Quân, phụ đề tiếng Việt căn chỉnh từng từ, phát hành theo lịch trên YouTube (@5phutcongnghevaai), TikTok (@namphut.congnghe) và Facebook Reels.</span></p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="https://www.youtube.com/@5phutcongnghevaai" target="_blank" rel="noopener noreferrer">Kênh YouTube @5phutcongnghevaai &nearr;</a>
          <a class="btn" href="./credits.html">Xem trang Ghi công Lê Ẩn</a>
        </div>
      </section>
      <section class="section">
        <div class="section-head vs-list-head">
          <h2>Danh sách {total_cnt} tập</h2>
          <span class="section-sub">Tập đã lên lịch mở thẳng YouTube · tập khác hiện ngày dự kiến</span>
        </div>
        <div class="video-series-grid">{"".join(rows)}</div>
      </section>
    </main>"""

    (DOCS / "videos.html").write_text(
        render_shell("Series 11 Video Lồng Tiếng Việt",
                     "11 video hướng dẫn Grok Bot chính thức của xAI, lồng tiếng Việt bởi Lê Ẩn với phụ đề căn từng từ. "
                     "Lịch phát hành trên YouTube, TikTok và Facebook Reels.",
                     "./", "videos", body, page_path="videos.html",
                     json_ld=[breadcrumb_ld(("Hướng dẫn", "index.html"), ("Series Video", "videos.html"))]),
        encoding="utf-8",
    )


def build_credits_page() -> None:
    """Build dedicated Lê Ẩn credits HTML page (docs/credits.html) and Markdown file (markdown/CREDITS.md)."""
    cred = SITE_META["credits"]

    channels_html = []
    md_channels = []
    for ch in cred["channels"]:
        icon = SVG_ICONS.get(ch["id"], SVG_ICONS["github"])
        channels_html.append(f"""
        <a class="channel-card" href="{html_lib.escape(ch['url'])}" target="_blank" rel="noopener noreferrer">
          <div class="channel-head">
            <div class="channel-title-wrap">
              <div class="channel-icon">{icon}</div>
              <div>
                <div class="channel-platform">{html_lib.escape(ch['platform'])}</div>
                <div class="channel-handle">{html_lib.escape(ch['label'])}</div>
              </div>
            </div>
            <span class="badge">Mở liên kết &nearr;</span>
          </div>
          <p>{html_lib.escape(ch['description'])}</p>
        </a>""")
        md_channels.append(f"- **{ch['platform']} — [{ch['label']}]({ch['url']})**: {ch['description']}")

    pillars_html = []
    md_pillars = []
    for p in cred["pillars"]:
        pillars_html.append(f"""
        <div class="pillar-card">
          <div class="pillar-kicker">{html_lib.escape(p['kicker'])}</div>
          <h3>{html_lib.escape(p['title'])}</h3>
          <p>{html_lib.escape(p['detail'])}</p>
        </div>""")
        md_pillars.append(f"### {p['kicker']} — {p['title']}\n\n{p['detail']}\n")

    notes_li = "".join(f"<li>{html_lib.escape(n)}</li>" for n in cred["pipeline_notes"])
    md_notes = "\n".join(f"- {n}" for n in cred["pipeline_notes"])

    body = f"""
    <main class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="./index.html">Hướng dẫn</a><span>/</span><span>Ghi công · {html_lib.escape(cred['author_name'])}</span>
      </nav>

      <section class="credits-hero">
        <img class="credits-avatar" src="{avatar_src("./", 224)}" alt="{html_lib.escape(cred['author_name'])}" width="112" height="112"/>
        <div>
          <div class="hero-kicker" style="margin-bottom:12px;"><span class="hero-kicker-dot" aria-hidden="true"></span>Biên tập · Chuyển ngữ · Sản xuất Video AI</div>
          <h1>{html_lib.escape(cred['author_name'])} <span style="font-weight:400;color:var(--text-dim);">({html_lib.escape(cred['author_handle'])})</span></h1>
          <p class="credits-role">{html_lib.escape(cred['subtitle'])}</p>
          <p class="credits-bio">{html_lib.escape(cred['bio'])}</p>
          <div class="hero-actions" style="margin-top:20px;">
            <a class="btn btn-primary" href="./index.html#all-guides">Đọc 19 hướng dẫn tiếng Việt</a>
            <a class="btn" href="./videos.html">Xem Series 11 Video</a>
            <a class="btn" href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer">Mã nguồn trên GitHub &nearr;</a>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="section-head">
          <h2>Kênh chính thức &amp; Phát hành</h2>
          <span class="section-sub">Theo dõi cập nhật tài liệu và series video lồng tiếng</span>
        </div>
        <div class="channels-grid">{"".join(channels_html)}</div>
      </section>

      <section class="section">
        <div class="section-head">
          <h2>Phạm vi thực hiện dự án</h2>
          <span class="section-sub">Quy trình đồng bộ văn bản, hình ảnh minh họa và âm thanh</span>
        </div>
        <div class="pillars-grid">{"".join(pillars_html)}</div>
      </section>

      <section class="section" style="padding-top:10px;">
        <div class="notice-box">
          <h3>Ghi nhận bản quyền &amp; Nguồn gốc tài liệu</h3>
          <ul>{notes_li}</ul>
        </div>
      </section>
    </main>"""

    (DOCS / "credits.html").write_text(
        render_shell(f"Ghi công · {cred['author_name']}", cred["subtitle"], "./", "credits", body, page_path="credits.html",
                     json_ld=[{"@context": "https://schema.org", "@type": "ProfilePage", "url": f"{PAGES_URL}credits.html",
                               "inLanguage": "vi", "mainEntity": {
                                   "@type": "Person", "name": cred["author_name"],
                                   "alternateName": cred["author_handle"],
                                   "description": cred["subtitle"],
                                   "image": f"{PAGES_URL}assets/avatars/le-an-224.png",
                                   "sameAs": [ch["url"] for ch in cred["channels"] if ch.get("url")]}},
                              breadcrumb_ld(("Hướng dẫn", "index.html"), ("Ghi công", "credits.html"))]),
        encoding="utf-8",
    )

    md_content = "\n".join([
        f"# Ghi công — {cred['author_name']} ({cred['author_handle']})",
        "",
        f'<img src="../docs/assets/avatars/{cred["avatar_filename"]}" alt="{cred["author_name"]}" width="96" />',
        "",
        f"> {cred['subtitle']}",
        "",
        cred["bio"],
        "",
        "## Kênh chính thức & Phát hành",
        "",
        *md_channels,
        "",
        "## Phạm vi thực hiện dự án",
        "",
        *md_pillars,
        "## Ghi nhận bản quyền & Nguồn gốc",
        "",
        md_notes,
        "",
    ])
    (MD_DIR / "CREDITS.md").write_text(md_content, encoding="utf-8")


def build_search_index(guides: dict[str, dict[str, Any]]) -> None:
    """Build docs/assets/js/search-index.json for the global Cmd/Ctrl+K command palette."""
    items: list[dict[str, str]] = []
    for meta in SITE_DATA["articles"]:
        slug = meta["slug"]
        g = guides[slug]
        items.append({
            "kind": "Hướng dẫn",
            "title": g["title"],
            "subtitle": f"{g['category_name_vi']} · {g.get('author_name') or 'xAI'}",
            "meta": g.get("subtitle", ""),
            "url": f"guides/{slug}.html",
        })
    for c in CAT_ORDER:
        cm = SITE_META["categories"][c]
        items.append({
            "kind": "Chuyên mục",
            "title": cm["title_vi"],
            "subtitle": cm["description_vi"][:110] + "...",
            "meta": cm["name_vi"],
            "url": f"categories/{c}.html",
        })
        for v in cm.get("watch_videos_vi", []):
            items.append({
                "kind": f"Video {v['ep']}",
                "title": f"{v['ep']}: {v['title_vi']}",
                "subtitle": f"{cm['name_vi']} · {v.get('speaker') or 'xAI'} · {v['duration']}",
                "meta": v.get("scheduled_display", ""),
                "url": f"videos.html#{v['ep'].lower()}",
            })
    cred = SITE_META["credits"]
    items.append({
        "kind": "Ghi công",
        "title": f"{cred['author_name']} ({cred['author_handle']}) — Ghi công & Kênh phát hành",
        "subtitle": cred["subtitle"],
        "meta": "5 Phút Công Nghệ & AI, TikTok, Facebook, GitHub",
        "url": "credits.html",
    })
    (DOCS / "assets" / "js" / "search-index.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def build_markdown(guides: dict[str, dict[str, Any]]) -> None:
    valid_slugs = set(guides.keys())
    cats = SITE_META["categories"]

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
        lines.append("- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)")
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

    md_idx = [
        "# Hướng dẫn Grok Bot (Tiếng Việt — Bộ Markdown)",
        "",
        f"Trang web tương tác (GitHub Pages): [{PAGES_URL}]({PAGES_URL})  ",
        "Trang ghi công thực hiện: [Lê Ẩn (CREDITS.md)](./CREDITS.md)",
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
        f"- **Trang ghi công (Lê Ẩn):** [{PAGES_URL}credits.html]({PAGES_URL}credits.html) · [markdown/CREDITS.md](./markdown/CREDITS.md)",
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

    lines.extend([
        "",
        "## Ghi công",
        "",
        f'<img src="./docs/assets/avatars/{SITE_META["credits"]["avatar_filename"]}" alt="{SITE_META["credits"]["author_name"]}" width="56" />',
        "",
        f"Biên tập, chuyển ngữ, Việt hóa hình ảnh và sản xuất series video lồng tiếng Việt bởi **Lê Ẩn (`@anlvdt`)** — [Trang ghi công]({PAGES_URL}credits.html).",
    ])

    (ROOT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (ROOT / ".gitignore").write_text("source/\n__pycache__/\n*.pyc\n.DS_Store\n*.log\n", encoding="utf-8")


def build_404() -> None:
    """Branded 404 (served by GitHub Pages at any depth, so links use the absolute site path)."""
    base = "/grok-bot-guides-vi/"
    body = f"""
    <main class="container">
      <section class="hero not-found">
        <div class="hero-kicker"><span class="hero-kicker-dot" aria-hidden="true"></span>Lỗi 404</div>
        <h1>Không tìm thấy trang này</h1>
        <p class="lead">Đường dẫn có thể đã đổi hoặc gõ nhầm. Thử tìm nhanh bài bạn cần, hoặc quay lại lộ trình học.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{base}index.html">Về trang chủ</a>
          <button class="btn" type="button" data-open-search>Tìm bài hướng dẫn</button>
          <a class="btn" href="{base}videos.html">Series video</a>
        </div>
      </section>
    </main>"""
    html = render_shell("Không tìm thấy trang", "Trang bạn tìm không tồn tại trên Hướng dẫn Grok Bot tiếng Việt.",
                        base, "", body, page_path="404.html")
    html = html.replace('<meta name="description"', '<meta name="robots" content="noindex"/>\n  <meta name="description"', 1)
    (DOCS / "404.html").write_text(html, encoding="utf-8")


def build_sitemap(guides: dict[str, dict[str, Any]]) -> None:
    urls = [("", "1.0"), ("videos.html", "0.8"), ("credits.html", "0.5")]
    urls += [(f"categories/{c}.html", "0.7") for c in CAT_ORDER]
    urls += [(f"guides/{a['slug']}.html", "0.9") for a in SITE_DATA["articles"]]
    rows = "".join(f"  <url><loc>{PAGES_URL}{u}</loc><priority>{pr}</priority></url>\n" for u, pr in urls)
    (DOCS / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n',
        encoding="utf-8")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {PAGES_URL}sitemap.xml\n", encoding="utf-8")


def main() -> None:
    guides = load_guides()
    assert len(guides) == 19, f"Expected 19 guides, got {len(guides)}"
    build_assets()
    build_index(guides)
    build_categories(guides)
    build_articles(guides)
    build_videos_page()
    build_credits_page()
    build_404()
    build_sitemap(guides)
    build_search_index(guides)
    build_markdown(guides)
    build_root_readme_and_gitignore(guides)
    print("Built docs/ (index + 9 categories + 19 guides + videos.html + credits.html + search-index.json) and markdown/ (README + CREDITS + 19 guides) + root README.md.")


if __name__ == "__main__":
    main()
