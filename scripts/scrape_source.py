#!/usr/bin/env python3
"""Fetch and parse all pages, structured blocks, images, videos, and avatars from https://x.ai/bot/guides."""

from __future__ import annotations

import concurrent.futures
import hashlib
import html as html_lib
import json
import os
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "source"
EN_DIR = SOURCE_DIR / "en"
IMG_ORIG_DIR = SOURCE_DIR / "images_orig"
DOCS_ASSETS = ROOT / "docs" / "assets"
VID_DIR = DOCS_ASSETS / "videos"
AVATAR_DIR = DOCS_ASSETS / "avatars"

BASE_URL = "https://x.ai"
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

CATEGORIES = [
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

ARTICLE_SLUGS = [
    "grok-bot-101",
    "grok-bot-for-work",
    "templates-for-grok-bot",
    "how-i-run-multiple-teams-of-grok-bots",
    "designing-grok-bot-with-grok-bot",
    "grok-bot-for-engineering",
    "grok-bot-for-linear",
    "grok-bot-for-mobile-app-development",
    "grok-bot-for-pms",
    "grok-bot-for-marketing",
    "grok-bot-for-performance-marketing",
    "grok-bot-for-gtm",
    "grok-bot-for-founder-led-sales",
    "grok-bot-for-sdrs",
    "grok-bot-for-clay",
    "grok-bot-for-post-sales",
    "grok-bot-for-support",
    "grok-bot-for-recruiting",
    "grok-bot-for-legal-ops",
]

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


@dataclass
class Node:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list[Any] = field(default_factory=list)  # Node or str

    def text(self) -> str:
        parts: list[str] = []
        for c in self.children:
            if isinstance(c, str):
                parts.append(c)
            else:
                if c.tag in ("script", "style", "svg"):
                    continue
                if c.tag == "br":
                    parts.append(" ")
                else:
                    parts.append(c.text())
        return re.sub(r"\s+", " ", "".join(parts)).strip()

    def raw_text(self) -> str:
        parts: list[str] = []
        for c in self.children:
            if isinstance(c, str):
                parts.append(c)
            else:
                if c.tag in ("script", "style", "svg"):
                    continue
                if c.tag == "br":
                    parts.append("\n")
                else:
                    parts.append(c.raw_text())
        return "".join(parts)

    def inner_html_inline(self) -> str:
        out: list[str] = []
        for c in self.children:
            if isinstance(c, str):
                out.append(html_lib.escape(c))
            else:
                if c.tag in ("script", "style", "svg"):
                    continue
                if c.tag == "br":
                    out.append("<br/>")
                elif c.tag in ("a", "strong", "b", "em", "i", "code", "span"):
                    if c.tag == "a":
                        href = html_lib.escape(c.attrs.get("href", ""), quote=True)
                        out.append(f'<a href="{href}">{c.inner_html_inline()}</a>')
                    elif c.tag == "span":
                        out.append(c.inner_html_inline())
                    else:
                        t = "strong" if c.tag == "b" else ("em" if c.tag == "i" else c.tag)
                        out.append(f"<{t}>{c.inner_html_inline()}</{t}>")
                else:
                    out.append(c.inner_html_inline())
        s = "".join(out)
        return re.sub(r"\s+", " ", s).strip()

    def find_all(self, predicate) -> list["Node"]:
        res: list[Node] = []
        if predicate(self):
            res.append(self)
        for c in self.children:
            if isinstance(c, Node):
                res.extend(c.find_all(predicate))
        return res

    def find_first(self, predicate) -> "Node | None":
        if predicate(self):
            return self
        for c in self.children:
            if isinstance(c, Node):
                found = c.find_first(predicate)
                if found is not None:
                    return found
        return None


class TreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("document")
        self.stack: list[Node] = [self.root]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_dict = {k: (v if v is not None else "") for k, v in attrs}
        node = Node(tag=tag.lower(), attrs=attr_dict)
        self.stack[-1].children.append(node)
        if node.tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_dict = {k: (v if v is not None else "") for k, v in attrs}
        node = Node(tag=tag.lower(), attrs=attr_dict)
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in VOID_TAGS:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == t:
                del self.stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if data:
            self.stack[-1].children.append(data)


def parse_html(raw: str) -> Node:
    tb = TreeBuilder()
    tb.feed(raw)
    tb.close()
    return tb.root


def fetch_url(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def normalize_media_url(url: str) -> str:
    if not url:
        return ""
    url = url.strip()
    if url.startswith("/"):
        url = BASE_URL + url
    url = re.sub(r"/cdn-cgi/image/[^/]+/", "/", url)
    return url


def extract_rsc_chunks(html_str: str) -> str:
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', html_str, re.S)
    decoded = []
    for c in chunks:
        try:
            decoded.append(json.loads(f'"{c}"'))
        except Exception:
            decoded.append(c)
    return "\n".join(decoded)


def extract_json_array_after(text: str, key: str, pick_last: bool = False) -> list[dict[str, Any]]:
    idx = text.rfind(f'"{key}":') if pick_last else text.find(f'"{key}":')
    if idx == -1:
        return []
    start = text.find("[", idx)
    if start == -1:
        return []
    depth = 0
    in_str = False
    esc = False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start : i + 1])
                    except Exception:
                        return []
    return []


def has_class(node: Node, cls: str) -> bool:
    return cls in node.attrs.get("class", "").split()


def parse_prose_node(node: Node, blocks: list[dict[str, Any]], slug: str) -> None:
    if node.tag in ("script", "style", "svg"):
        return

    # Bot card grid (e.g. grok-bot-for-pms)
    if node.tag == "div" and has_class(node, "not-prose") and any(
        isinstance(c, Node) and c.tag == "article" and c.attrs.get("role") == "button"
        for c in node.children
    ):
        cards = []
        for c in node.children:
            if isinstance(c, Node) and c.tag == "article":
                # extract kicker, title, paragraphs
                kicker = ""
                title = ""
                paras = []
                # In card: first span with text is kicker, h3/p/span...
                h3 = c.find_first(lambda n: n.tag in ("h3", "h4"))
                if h3:
                    title = h3.text()
                # find kicker: span inside header
                spans = [s.text() for s in c.find_all(lambda n: n.tag == "span") if s.text() and s.text() != title and s.text() != "View more"]
                if spans:
                    # take shortest upper/label span
                    kicker = spans[0]
                for p in c.find_all(lambda n: n.tag == "p"):
                    pt = p.text()
                    if pt:
                        paras.append({"text": pt, "html": p.inner_html_inline()})
                cards.append({"kicker": kicker, "title": title, "paragraphs": paras})
        if cards:
            blocks.append({"type": "bot_grid", "cards": cards})
        return

    # Bot share/add banner card (e.g. grok-bot-for-linear)
    if node.tag == "div" and has_class(node, "not-prose") and node.find_first(
        lambda n: n.tag == "a" and "Add" in n.text() and "Grok Bot" in n.text()
    ):
        a = node.find_first(lambda n: n.tag == "a")
        title_node = node.find_first(lambda n: n.tag in ("h3", "h4", "p", "div") and n.text() and not n.find_first(lambda x: x.tag == "a"))
        ps = [p.text() for p in node.find_all(lambda n: n.tag == "p") if p.text()]
        # collect distinct text chunks
        texts = []
        for ch in node.children:
            if isinstance(ch, Node) and ch.tag != "span":
                pass
        # simpler: find inner text blocks
        all_p = [n.text() for n in node.find_all(lambda n: n.tag in ("h3", "h4", "p", "div")) if n.text() and not n.find_first(lambda x: x.tag in ("h3", "h4", "p"))]
        title = ""
        desc = ""
        # inspect specific structure: usually div > p/span title + p desc
        for n in node.find_all(lambda x: x.tag in ("h3", "h4", "p", "span")):
            t = n.text()
            if not t or (a and t == a.text()):
                continue
            if not title and len(t) < 80:
                title = t
            elif t != title and t not in title and len(t) > len(desc):
                desc = t
        blocks.append({
            "type": "bot_banner",
            "title": title,
            "description": desc,
            "cta_text": a.text() if a else "Add to Grok Bot",
            "href": a.attrs.get("href", "") if a else "",
        })
        return

    # Video block
    if node.tag == "div" and has_class(node, "not-prose") and node.find_first(lambda n: n.tag == "video"):
        v = node.find_first(lambda n: n.tag == "video")
        src = normalize_media_url(v.attrs.get("src", ""))
        if not src:
            s = v.find_first(lambda n: n.tag == "source")
            if s:
                src = normalize_media_url(s.attrs.get("src", ""))
        cap_node = node.find_first(lambda n: n.tag == "figcaption")
        blocks.append({
            "type": "video",
            "src": src,
            "filename": src.split("/")[-1],
            "caption": cap_node.text() if cap_node else "",
        })
        return

    # Pre / Code block (either direct <pre> or wrapped in not-prose showcase)
    if node.tag == "pre":
        code = node.find_first(lambda n: n.tag == "code") or node
        lines = []
        line_spans = code.find_all(lambda n: n.tag == "span" and has_class(n, "line"))
        if line_spans:
            for ls in line_spans:
                lines.append(ls.raw_text())
            txt = "\n".join(lines).strip("\n")
        else:
            txt = code.raw_text().strip("\n")
        blocks.append({"type": "code", "text": txt})
        return

    if node.tag in ("div", "span") and has_class(node, "not-prose"):
        # Check for <pre> inside (prompt showcase)
        pres = node.find_all(lambda n: n.tag == "pre")
        if pres:
            for p in pres:
                parse_prose_node(p, blocks, slug)
            return
        # Check for <img> inside (avoid creator/author avatars)
        imgs = [im for im in node.find_all(lambda n: n.tag == "img") if "creators/" not in im.attrs.get("src", "") and "author-" not in im.attrs.get("src", "")]
        if imgs:
            for im in imgs:
                src = normalize_media_url(im.attrs.get("src", ""))
                alt = im.attrs.get("alt", "").strip()
                # Check caption in span/figcaption sibling
                cap = ""
                for cap_n in node.find_all(lambda n: n.tag in ("figcaption", "p")):
                    ct = cap_n.text()
                    if ct and ct != alt:
                        cap = ct
                        break
                blocks.append({
                    "type": "image",
                    "src": src,
                    "orig_filename": src.split("/")[-1],
                    "alt": alt,
                    "caption": cap,
                })
            return

    if node.tag in ("h1", "h2", "h3", "h4"):
        t = node.text()
        if t:
            blocks.append({"type": "heading", "level": int(node.tag[1]), "text": t, "id": node.attrs.get("id", "")})
        return

    if node.tag == "p":
        imgs = [im for im in node.find_all(lambda n: n.tag == "img") if "creators/" not in im.attrs.get("src", "") and "author-" not in im.attrs.get("src", "")]
        if imgs:
            prose_parts = []
            for c in node.children:
                if isinstance(c, str):
                    if c.strip():
                        prose_parts.append(c.strip())
                elif not (c.tag in ("span", "div") and has_class(c, "not-prose")) and c.tag != "img":
                    ct = c.text()
                    if ct:
                        prose_parts.append(ct)
            if prose_parts:
                blocks.append({"type": "paragraph", "text": " ".join(prose_parts), "html": node.inner_html_inline()})
            for im in imgs:
                src = normalize_media_url(im.attrs.get("src", ""))
                alt = im.attrs.get("alt", "").strip()
                blocks.append({"type": "image", "src": src, "orig_filename": src.split("/")[-1], "alt": alt, "caption": ""})
            return
        t = node.text()
        if t:
            blocks.append({"type": "paragraph", "text": t, "html": node.inner_html_inline()})
        return

    if node.tag in ("ul", "ol"):
        items = []
        extra_imgs = []
        for c in node.children:
            if isinstance(c, Node) and c.tag == "li":
                li_imgs = [im for im in c.find_all(lambda n: n.tag == "img") if "creators/" not in im.attrs.get("src", "") and "author-" not in im.attrs.get("src", "")]
                for im in li_imgs:
                    src = normalize_media_url(im.attrs.get("src", ""))
                    extra_imgs.append({"type": "image", "src": src, "orig_filename": src.split("/")[-1], "alt": im.attrs.get("alt", "").strip(), "caption": ""})
                lt = c.text()
                if lt:
                    items.append({"text": lt, "html": c.inner_html_inline()})
        if items:
            blocks.append({"type": "list", "ordered": node.tag == "ol", "items": items})
        blocks.extend(extra_imgs)
        return

    if node.tag == "blockquote":
        t = node.text()
        if t:
            blocks.append({"type": "blockquote", "text": t, "html": node.inner_html_inline()})
        return

    if node.tag == "table":
        headers = []
        rows = []
        thead = node.find_first(lambda n: n.tag == "thead")
        if thead:
            for th in thead.find_all(lambda n: n.tag in ("th", "td")):
                headers.append({"text": th.text(), "html": th.inner_html_inline()})
        tbody = node.find_first(lambda n: n.tag == "tbody") or node
        for tr in tbody.find_all(lambda n: n.tag == "tr"):
            # skip header row if already parsed in thead
            if thead and tr in thead.find_all(lambda n: n.tag == "tr"):
                continue
            cells = [{"text": td.text(), "html": td.inner_html_inline()} for td in tr.find_all(lambda n: n.tag in ("td", "th"))]
            if cells:
                rows.append(cells)
        blocks.append({"type": "table", "headers": headers, "rows": rows})
        return

    if node.tag == "hr":
        blocks.append({"type": "hr"})
        return

    if node.tag == "img":
        src = normalize_media_url(node.attrs.get("src", ""))
        if src and "creators/" not in src and "author-" not in src:
            blocks.append({"type": "image", "src": src, "orig_filename": src.split("/")[-1], "alt": node.attrs.get("alt", "").strip(), "caption": ""})
        return

    # Recurse into generic container (div, span, figure, section)
    for c in node.children:
        if isinstance(c, Node):
            parse_prose_node(c, blocks, slug)


def parse_article(slug: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    raw_html = fetch_url(f"{BASE_URL}/bot/guides/{slug}").decode("utf-8", "ignore")
    tree = parse_html(raw_html)
    # Outer <article>
    article = tree.find_first(lambda n: n.tag == "article")
    if not article:
        raise RuntimeError(f"No <article> found for {slug}")

    # Breadcrumb category
    cat_slug = ""
    cat_name = ""
    nav = article.find_first(lambda n: n.tag == "nav")
    if nav:
        links = nav.find_all(lambda n: n.tag == "a")
        if len(links) >= 2:
            href = links[-1].attrs.get("href", "")
            cat_slug = href.rstrip("/").split("/")[-1]
            cat_name = links[-1].text()

    # Date
    time_n = article.find_first(lambda n: n.tag == "time")
    date_iso = time_n.attrs.get("dateTime", time_n.attrs.get("datetime", "")) if time_n else ""
    date_display = time_n.text() if time_n else ""

    # Title
    h1 = article.find_first(lambda n: n.tag == "h1")
    title = h1.text() if h1 else ""

    # Subtitle (first direct p in article before hr)
    subtitle = ""
    for c in article.children:
        if isinstance(c, Node) and c.tag == "p":
            subtitle = c.text()
            break

    # Prose container
    prose = article.find_first(lambda n: n.tag == "div" and has_class(n, "prose"))
    blocks: list[dict[str, Any]] = []
    if prose:
        parse_prose_node(prose, blocks, slug)

    # Author
    author_name = ""
    art_text = article.text()
    m_auth = re.search(r"—\s*Written by\s+(.+)$", art_text)
    if m_auth:
        author_name = m_auth.group(1).strip()

    # Author image from RSC or article
    rsc = extract_rsc_chunks(raw_html)
    author_avatar = ""
    m_av = re.search(r"https://media\.x\.ai/[^\"\\]*author-[^\"\\]+", rsc + raw_html)
    if m_av:
        author_avatar = normalize_media_url(m_av.group(0))

    # Word count check
    full_words = len(art_text.split())
    extracted_parts = [title, subtitle]
    for b in blocks:
        if b["type"] in ("heading", "paragraph", "blockquote", "code"):
            extracted_parts.append(b["text"])
        elif b["type"] == "list":
            extracted_parts.extend(it["text"] for it in b["items"])
        elif b["type"] == "table":
            extracted_parts.extend(h["text"] for h in b["headers"])
            for r in b["rows"]:
                extracted_parts.extend(c["text"] for c in r)
        elif b["type"] == "bot_grid":
            for card in b["cards"]:
                extracted_parts.extend([card["kicker"], card["title"]] + [p["text"] for p in card["paragraphs"]])
        elif b["type"] == "image":
            if b.get("caption"):
                extracted_parts.append(b["caption"])
            elif b.get("alt"):
                extracted_parts.append(b["alt"])
        elif b["type"] == "bot_banner":
            extracted_parts.extend([b["title"], b["description"], b["cta_text"]])
    ext_words = len(" ".join(extracted_parts).split())
    diff_pct = abs(full_words - ext_words) / max(1, full_words) * 100

    data = {
        "slug": slug,
        "source_url": f"{BASE_URL}/bot/guides/{slug}",
        "category_slug": cat_slug,
        "category_name_en": cat_name,
        "date_iso": date_iso,
        "date_display": date_display,
        "title": title,
        "subtitle": subtitle,
        "author_name": author_name,
        "author_avatar_url": author_avatar,
        "word_count_raw": full_words,
        "word_count_extracted": ext_words,
        "word_diff_pct": round(diff_pct, 2),
        "blocks": blocks,
    }
    return data, blocks


def parse_index() -> dict[str, Any]:
    raw = fetch_url(f"{BASE_URL}/bot/guides").decode("utf-8", "ignore")
    tree = parse_html(raw)
    main = tree.find_first(lambda n: n.tag == "main")
    h1 = main.find_first(lambda n: n.tag == "h1")
    # Extract subtitle near h1
    hero_p = main.find_first(lambda n: n.tag == "p")
    # Extract featured & all guide links from main
    featured = []
    all_guides = []
    # Find sections by heading
    featured_h2 = main.find_first(lambda n: n.tag == "h2" and "Featured" in n.text())
    all_h2 = main.find_first(lambda n: n.tag == "h2" and "All guides" in n.text())
    # Walk anchors in main
    in_featured = False
    in_all = False
    for n in main.find_all(lambda x: x.tag in ("h2", "a")):
        if n.tag == "h2":
            t = n.text()
            in_featured = "Featured" in t
            in_all = "All guides" in t
        elif n.tag == "a":
            href = n.attrs.get("href", "")
            if href.startswith("/bot/guides/"):
                slug = href.split("/")[-1]
                if slug in ARTICLE_SLUGS:
                    # Extract texts inside card
                    ps = [x.text() for x in n.find_all(lambda x: x.tag in ("span", "p", "h3", "div")) if x.text() and not x.find_first(lambda y: y.tag in ("span", "p", "h3"))]
                    img = n.find_first(lambda x: x.tag == "img")
                    thumb = normalize_media_url(img.attrs.get("src", "")) if img else ""
                    item = {"slug": slug, "href": href, "texts": ps, "raw_text": n.text(), "thumb": thumb}
                    if in_featured:
                        featured.append(item)
                    elif in_all:
                        all_guides.append(item)
    return {
        "hero_title": h1.text() if h1 else "Grok Bot Guides",
        "hero_subtitle": hero_p.text() if hero_p else "",
        "featured": featured,
        "all_guides": all_guides,
    }


def parse_category(cat: str) -> dict[str, Any]:
    raw = fetch_url(f"{BASE_URL}/bot/guides/{cat}").decode("utf-8", "ignore")
    tree = parse_html(raw)
    main = tree.find_first(lambda n: n.tag == "main")
    h1 = main.find_first(lambda n: n.tag == "h1")
    # Lead paragraph after h1
    ps = main.find_all(lambda n: n.tag == "p")
    desc = ps[0].text() if ps else ""
    rsc = extract_rsc_chunks(raw)
    videos = extract_json_array_after(rsc, "videos")
    bots = extract_json_array_after(rsc, "bots", pick_last=True)
    for b in bots:
        if "imageUrl" in b:
            b["imageUrl"] = normalize_media_url(b["imageUrl"])
    # Guides in this category
    guide_slugs = []
    for a in main.find_all(lambda n: n.tag == "a"):
        href = a.attrs.get("href", "")
        if href.startswith("/bot/guides/"):
            s = href.split("/")[-1]
            if s in ARTICLE_SLUGS and s not in guide_slugs:
                guide_slugs.append(s)
    return {
        "slug": cat,
        "title": h1.text() if h1 else cat,
        "description": desc,
        "guides": guide_slugs,
        "watch_videos": videos,
        "recommended_bots": bots,
    }


def download_file(url: str, dest: Path) -> int:
    if dest.exists() and dest.stat().st_size > 0:
        return dest.stat().st_size
    dest.parent.mkdir(parents=True, exist_ok=True)
    import subprocess
    if dest.suffix.lower() in (".mp4", ".webm"):
        res = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", url, "-c", "copy", "-movflags", "+faststart", str(dest)], capture_output=True, text=True)
        if res.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
            raise RuntimeError(f"Failed downloading video {url}: {res.stderr}")
        return dest.stat().st_size
    try:
        req = urllib.request.Request(url, headers={**HEADERS, "Referer": "https://x.ai/"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        dest.write_bytes(data)
        return len(data)
    except Exception as e:
        res = subprocess.run(["curl", "-fsSL", "-A", HEADERS["User-Agent"], "-e", "https://x.ai/", "-o", str(dest), url], capture_output=True, text=True)
        if res.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
            raise RuntimeError(f"Failed downloading {url}: {e} | curl: {res.stderr}") from e
        return dest.stat().st_size


def main() -> None:
    EN_DIR.mkdir(parents=True, exist_ok=True)
    IMG_ORIG_DIR.mkdir(parents=True, exist_ok=True)
    VID_DIR.mkdir(parents=True, exist_ok=True)
    AVATAR_DIR.mkdir(parents=True, exist_ok=True)

    print("1. Parsing index and 9 categories...")
    index_data = parse_index()
    with concurrent.futures.ThreadPoolExecutor(max_workers=9) as ex:
        cat_data = list(ex.map(parse_category, CATEGORIES))

    print("2. Parsing 19 articles...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        art_results = list(ex.map(parse_article, ARTICLE_SLUGS))

    articles_summary = []
    image_manifest = []
    video_downloads = []
    avatar_downloads = []
    seen_imgs = set()

    for art, _ in art_results:
        out_path = EN_DIR / f"{art['slug']}.json"
        out_path.write_text(json.dumps(art, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  {art['slug']:40s} | raw={art['word_count_raw']:4d} | ext={art['word_count_extracted']:4d} | diff={art['word_diff_pct']:4.1f}% | blocks={len(art['blocks']):2d}")

        img_idx = 0
        for b_idx, b in enumerate(art["blocks"]):
            if b["type"] == "image":
                img_idx += 1
                url = b["src"]
                orig_fn = url.split("/")[-1]
                ext = os.path.splitext(orig_fn)[1].lower() or ".png"
                local_orig = IMG_ORIG_DIR / f"{art['slug']}__{img_idx:02d}_{orig_fn}"
                # Output localized filename in docs/assets/images/
                # Keep .gif for gif, .png/.jpg matching clean output (we'll keep .png for rendered/edited PNGs or original ext)
                out_fn = f"{art['slug']}__{img_idx:02d}_{Path(orig_fn).stem}{ext}"
                b["image_id"] = f"{art['slug']}__{img_idx:02d}"
                b["local_orig"] = str(local_orig.relative_to(ROOT))
                b["localized_filename"] = out_fn
                if url not in seen_imgs:
                    seen_imgs.add(url)
                    image_manifest.append({
                        "id": b["image_id"],
                        "slug": art["slug"],
                        "index_in_article": img_idx,
                        "block_index": b_idx,
                        "orig_url": url,
                        "orig_filename": orig_fn,
                        "orig_path": str(local_orig.relative_to(ROOT)),
                        "out_filename": out_fn,
                        "alt_en": b["alt"],
                        "caption_en": b["caption"],
                        "ext": ext,
                    })
            elif b["type"] == "video":
                v_url = b["src"]
                v_fn = v_url.split("/")[-1]
                v_dest = VID_DIR / v_fn
                b["local_filename"] = v_fn
                video_downloads.append((v_url, v_dest))

        # Rewrite updated image/video fields back to source/en/<slug>.json
        out_path.write_text(json.dumps(art, ensure_ascii=False, indent=2), encoding="utf-8")

        if art["author_avatar_url"]:
            av_fn = art["author_avatar_url"].split("/")[-1]
            avatar_downloads.append((art["author_avatar_url"], AVATAR_DIR / av_fn))
            art["author_avatar_filename"] = av_fn
        else:
            art["author_avatar_filename"] = ""

        articles_summary.append({
            "slug": art["slug"],
            "title": art["title"],
            "subtitle": art["subtitle"],
            "category_slug": art["category_slug"],
            "category_name_en": art["category_name_en"],
            "date_iso": art["date_iso"],
            "date_display": art["date_display"],
            "author_name": art["author_name"],
            "author_avatar_filename": art["author_avatar_filename"],
            "word_count_raw": art["word_count_raw"],
            "word_count_extracted": art["word_count_extracted"],
        })

    for c in cat_data:
        for b in c.get("recommended_bots", []):
            iu = b.get("imageUrl", "")
            if iu:
                fn = iu.split("/")[-1]
                b["avatar_filename"] = fn
                avatar_downloads.append((iu, AVATAR_DIR / fn))

    print(f"\n3. Downloading {len(image_manifest)} article images, {len(video_downloads)} videos, {len(set(u for u,_ in avatar_downloads))} avatars...")
    dl_tasks = []
    for item in image_manifest:
        dl_tasks.append((item["orig_url"], ROOT / item["orig_path"]))
    for u, d in video_downloads:
        dl_tasks.append((u, d))
    seen_av = set()
    for u, d in avatar_downloads:
        if u not in seen_av:
            seen_av.add(u)
            dl_tasks.append((u, d))

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        list(ex.map(lambda pair: download_file(pair[0], pair[1]), dl_tasks))

    # Populate image dimensions
    for item in image_manifest:
        p = ROOT / item["orig_path"]
        try:
            with Image.open(p) as im:
                item["width"], item["height"] = im.size
                item["format"] = im.format
        except Exception as e:
            print(f"  WARN image {p}: {e}")
            item["width"], item["height"] = 0, 0

    site_data = {
        "index": index_data,
        "categories": cat_data,
        "articles": articles_summary,
    }
    (SOURCE_DIR / "site_data.json").write_text(json.dumps(site_data, ensure_ascii=False, indent=2), encoding="utf-8")
    (SOURCE_DIR / "image_manifest.json").write_text(json.dumps(image_manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    # Summary stats
    v_sizes = {d.name: round(d.stat().st_size / 1048576, 2) for _, d in video_downloads}
    print(f"\nDONE! Images: {len(image_manifest)}, Videos: {v_sizes}, Avatars: {len(list(AVATAR_DIR.glob('*')))}")


if __name__ == "__main__":
    main()
