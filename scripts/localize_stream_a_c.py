#!/usr/bin/env python3
"""Stream A & C image localization: crisp HTML->PNG (Playwright) + Pillow compositing for Heroes, Diagrams, Cards, and GIF."""

from __future__ import annotations

import base64
import html as html_lib
import io
import json
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ORIG_DIR = ROOT / "source" / "images_orig"
OUT_DIR = ROOT / "docs" / "assets" / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def img_to_data_uri(im: Image.Image, fmt: str = "PNG") -> str:
    buf = io.BytesIO()
    im.save(buf, format=fmt)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    mime = "image/jpeg" if fmt.upper() == "JPEG" else "image/png"
    return f"data:{mime};base64,{b64}"


def save_optimized(png_bytes: bytes, out_path: Path, max_width: int = 1920) -> None:
    im = Image.open(io.BytesIO(png_bytes))
    if im.width > max_width:
        nh = int(im.height * max_width / im.width)
        im = im.resize((max_width, nh), Image.Resampling.LANCZOS)
    if out_path.suffix.lower() in (".jpg", ".jpeg"):
        im.convert("RGB").save(out_path, format="JPEG", quality=90, optimize=True)
    else:
        im.save(out_path, format="PNG", optimize=True)


def remove_center_text_gradient(im: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    """Smoothly erase center text region using heavy Gaussian blur + feathered elliptical blend + subtle grain."""
    orig = im.convert("RGB")
    arr = np.array(orig, dtype=np.float32)
    x0, y0, x1, y1 = box
    h, w, _ = arr.shape
    x0, y0 = max(2, x0), max(2, y0)
    x1, y1 = min(w - 2, x1), min(h - 2, y1)

    # Create a mask covering white/near-white pixels + anti-alias halo inside box
    sub = arr[y0:y1, x0:x1]
    lum = 0.299 * sub[:, :, 0] + 0.587 * sub[:, :, 1] + 0.114 * sub[:, :, 2]
    sat = sub.max(axis=2) - sub.min(axis=2)
    bg_luma = float(np.percentile(lum, 30))
    text_mask_local = (lum > max(bg_luma + 12, 85)) & (sat < 65)
    m_img = Image.fromarray((text_mask_local.astype(np.uint8) * 255))
    m_img = m_img.filter(ImageFilter.MaxFilter(33))
    full_mask = Image.new("L", (w, h), 0)
    full_mask.paste(m_img, (x0, y0))

    # Iterative hole fill by progressive blur of non-text pixels
    work = orig.copy()
    mask_arr = np.array(full_mask) > 128
    # Replace text pixels with mean of border first
    w_arr = np.array(work, dtype=np.float32)
    for c in range(3):
        ch = w_arr[:, :, c]
        ch[mask_arr] = np.median(ch[y0:y1, x0:x1][~text_mask_local]) if (~text_mask_local).any() else np.median(ch)
    work = Image.fromarray(w_arr.astype(np.uint8))
    for r in (48, 28, 16, 8):
        blurred = work.filter(ImageFilter.GaussianBlur(radius=r))
        b_arr = np.array(blurred, dtype=np.float32)
        w_arr[mask_arr] = b_arr[mask_arr]
        work = Image.fromarray(w_arr.astype(np.uint8))

    # Add subtle film grain matching background
    rng = np.random.default_rng(42)
    w_arr[mask_arr] = np.clip(w_arr[mask_arr] + rng.normal(0, 3.0, size=(mask_arr.sum(), 3)), 0, 255)
    filled = Image.fromarray(w_arr.astype(np.uint8))
    soft_mask = full_mask.filter(ImageFilter.GaussianBlur(radius=6))
    return Image.composite(filled, orig, soft_mask)


SPLIT_HEROES = [
    ("grok-bot-for-work__01_grok_bot_for_work-ffe6e5cd.png", "Grok Bot<br>cho Công việc"),
    ("grok-bot-for-linear__01_grok_bot_for_linear-91ade7a5.png", "Grok Bot<br>cho Linear"),
    ("grok-bot-for-marketing__01_grok_bot_for_marketing-4b741aaf.png", "Grok Bot<br>cho Marketing"),
    ("grok-bot-for-performance-marketing__01_grok_bot_for_performance_marketing-copy-13908a90.png", "Grok Bot cho<br>Performance Marketing"),
    ("grok-bot-for-founder-led-sales__01_grok_bot_for_founderled_sales-d939c4a2.png", "Grok Bot cho<br>Bán hàng trực tiếp<br>từ Nhà sáng lập"),
    ("grok-bot-for-sdrs__01_grok_bot_for_sdrs-a063c33e.png", "Grok Bot<br>cho SDR"),
    ("grok-bot-for-clay__01_grok_bot_for_clay-8db85042.png", "Grok Bot<br>cho Clay"),
    ("grok-bot-for-post-sales__01_grok_bot_for_post_sales-2ae3553f.png", "Grok Bot cho<br>Chăm sóc sau bán"),
    ("grok-bot-for-recruiting__01_grok_bot_for_recruiting-d00d4402.png", "Grok Bot<br>cho Tuyển dụng"),
    ("grok-bot-for-legal-ops__01_grok_bot_for_legal_ops-b7caa656.png", "Grok Bot<br>cho Pháp chế"),
]

GRADIENT_HEROES = [
    ("grok-bot-101__01_grok-bot-guides-grok-bot-101-hero-7d861d71.jpg", "Grok Bot 101", "Cẩm nang nhập môn", (340, 290, 1260, 540)),
    ("templates-for-grok-bot__01_grok-bot-guides-templates-for-grok-bot-hero-71ea0009.jpg", "Mẫu Bot<br>cho Grok Bot", "", (360, 240, 1240, 610)),
    ("grok-bot-for-engineering__01_grok-bot-guides-grok-bot-for-engineering-hero-dc639380.jpg", "Grok Bot<br>cho Kỹ thuật", "", (300, 240, 1300, 620)),
    ("grok-bot-for-support__01_grok-bot-guides-grok-bot-for-support-hero-5af928c1.jpg", "Grok Bot cho<br>Hỗ trợ khách hàng", "", (160, 310, 1440, 540)),
]

FONT_LINK = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">'


def render_html(page, html_body: str, width: int, height: int) -> bytes:
    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8"/>
{FONT_LINK}
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px; height: {height}px; overflow: hidden;
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>"""
    page.set_viewport_size({"width": width, "height": height})
    page.set_content(doc, wait_until="networkidle")
    page.evaluate("() => document.fonts.ready")
    return page.screenshot(type="png")


def process_gif() -> None:
    fn = "designing-grok-bot-with-grok-bot__01_grok-bot-guides-designing-grok-bot-with-grok-bot-meet-the-team-b9959c98.gif"
    src = ORIG_DIR / fn
    dest = OUT_DIR / fn
    im = Image.open(src)
    duration = im.info.get("duration", 60)
    loop = im.info.get("loop", 0)
    # Use system font or Arial Unicode for crisp small labels in GIF
    font_candidates = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    font_path = next((p for p in font_candidates if Path(p).exists()), None)
    font = ImageFont.truetype(font_path, 13) if font_path else ImageFont.load_default()

    # Coordinates inside the 960x540 central white card:
    # Experiments is around (425, 245), Motion God (538, 245), figma bro (425, 368), DevBot (538, 368)
    # Add subtle Vietnamese sub-role tags cleanly right underneath each name
    tags = [
        (425, 261, "(Thử nghiệm)"),
        (538, 261, "(Chuyển động)"),
        (425, 384, "(Thiết kế Figma)"),
        (538, 384, "(Lập trình)"),
    ]
    frames = []
    for i in range(getattr(im, "n_frames", 1)):
        im.seek(i)
        fr = im.convert("RGBA")
        draw = ImageDraw.Draw(fr)
        for cx, cy, label in tags:
            bbox = draw.textbbox((0, 0), label, font=font)
            tw = bbox[2] - bbox[0]
            draw.text((cx - tw / 2, cy), label, fill=(113, 113, 122, 255), font=font)
        frames.append(fr.convert("P", palette=Image.Palette.ADAPTIVE, colors=255))

    frames[0].save(
        dest,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=loop,
        optimize=True,
    )
    print(f"GIF localized: {dest.name} ({len(frames)} frames)")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(device_scale_factor=1)

        # 1. Split-color heroes
        for fn, title_html in SPLIT_HEROES:
            im = Image.open(ORIG_DIR / fn).convert("RGB")
            w, h = im.size
            split_x = int(round(w * 0.42))
            right_c = im.getpixel((w - 10, 10))
            left_crop = im.crop((0, 0, split_x, h))
            left_uri = img_to_data_uri(left_crop)
            rc_hex = f"rgb({right_c[0]},{right_c[1]},{right_c[2]})"
            font_px = int(round(h * 0.088)) if title_html.count("<br>") <= 1 else int(round(h * 0.072))
            body = f"""
            <div style="width:{w}px;height:{h}px;display:flex;background:{rc_hex};">
              <img src="{left_uri}" style="width:{split_x}px;height:{h}px;display:block;flex-shrink:0;"/>
              <div style="flex:1;display:flex;align-items:center;padding-left:{int(w*0.065)}px;padding-right:{int(w*0.05)}px;">
                <div style="color:rgba(255,255,255,0.92);font-size:{font_px}px;font-weight:400;line-height:1.18;letter-spacing:-0.025em;">{title_html}</div>
              </div>
            </div>"""
            png = render_html(page, body, w, h)
            save_optimized(png, OUT_DIR / fn)
            print("Rendered split hero:", fn)

        # 2. Gradient heroes
        for fn, title_html, sub_html, box in GRADIENT_HEROES:
            im = Image.open(ORIG_DIR / fn).convert("RGB")
            w, h = im.size
            clean_bg = remove_center_text_gradient(im, box)
            bg_uri = img_to_data_uri(clean_bg, fmt="PNG")
            font_px = int(round(h * 0.115)) if "<br>" not in title_html else int(round(h * 0.10))
            sub_block = f'<div style="margin-top:18px;font-size:{int(h*0.042)}px;font-weight:400;color:rgba(255,255,255,0.78);letter-spacing:-0.01em;">{sub_html}</div>' if sub_html else ""
            body = f"""
            <div style="position:relative;width:{w}px;height:{h}px;">
              <img src="{bg_uri}" style="width:100%;height:100%;display:block;"/>
              <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px;">
                <div style="color:#ffffff;font-size:{font_px}px;font-weight:400;line-height:1.15;letter-spacing:-0.03em;text-shadow:0 2px 24px rgba(0,0,0,0.22);">{title_html}</div>
                {sub_block}
              </div>
            </div>"""
            png = render_html(page, body, w, h)
            save_optimized(png, OUT_DIR / fn)
            print("Rendered gradient hero:", fn)

        # 3. 02-meet-the-bots (1920x960)
        fn = "grok-bot-for-marketing__02_02-meet-the-bots-63172012.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        # Crop upper icons band (y=280..540) cleanly from original
        icons_band = im.crop((0, 270, 1920, 560))
        icons_uri = img_to_data_uri(icons_band)
        labels = [
            "Nghiên cứu<br>thị trường",
            "Marketing<br>sản phẩm",
            "Vận hành<br>website",
            "Performance<br>Marketing",
            "Phân tích<br>Marketing",
            "Quản lý<br>dự án",
        ]
        cols_html = "".join(
            f'<div style="flex:1;text-align:center;font-size:34px;line-height:1.25;color:#111111;font-weight:400;letter-spacing:-0.02em;">{l}</div>'
            for l in labels
        )
        body = f"""
        <div style="width:1920px;height:960px;background:#f8f8f8;display:flex;flex-direction:column;justify-content:center;align-items:center;">
          <img src="{icons_uri}" style="width:1920px;height:290px;display:block;"/>
          <div style="width:1760px;display:flex;gap:12px;margin-top:26px;padding:0 16px;">{cols_html}</div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 960), OUT_DIR / fn)
        print("Rendered:", fn)

        # 4. 03-campaign-workflow (1920x1080)
        fn = "grok-bot-for-marketing__03_03-campaign-workflow-fa1d5125.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        # Crop each of the 6 bot icons cleanly from 03-campaign-workflow
        top_bot = img_to_data_uri(im.crop((590, 120, 770, 240)))
        b1 = img_to_data_uri(im.crop((130, 415, 310, 595)))
        b2 = img_to_data_uri(im.crop((500, 425, 680, 595)))
        b3 = img_to_data_uri(im.crop((880, 415, 1040, 585)))
        b4 = img_to_data_uri(im.crop((1240, 410, 1415, 585)))
        b5 = img_to_data_uri(im.crop((1605, 420, 1790, 585)))
        step_items = [
            (b1, "Nghiên cứu<br>(Market Researcher)"),
            (b2, "Định vị<br>(Product Marketer)"),
            (b3, "Website<br>(Website Ops)"),
            (b4, "Quảng cáo<br>(Performance Marketer)"),
            (b5, "Hiệu suất<br>(Marketing Analyst)"),
        ]
        row_html = ""
        for idx, (ico, lbl) in enumerate(step_items):
            row_html += f"""
            <div style="width:320px;display:flex;flex-direction:column;align-items:center;text-align:center;">
              <img src="{ico}" style="height:155px;width:auto;object-fit:contain;margin-bottom:26px;"/>
              <div style="font-size:29px;line-height:1.32;color:#111111;letter-spacing:-0.015em;">{lbl}</div>
            </div>"""
            if idx < len(step_items) - 1:
                row_html += '<div style="width:70px;display:flex;align-items:center;justify-content:center;padding-bottom:95px;color:#71717a;font-size:36px;">&#8594;</div>'
        body = f"""
        <div style="width:1920px;height:1080px;background:#ffffff;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40px 60px;">
          <div style="display:flex;align-items:center;gap:28px;margin-bottom:26px;">
            <img src="{top_bot}" style="height:105px;width:auto;"/>
            <div style="font-size:34px;color:#111111;letter-spacing:-0.02em;">Điều phối (Quản lý dự án)</div>
          </div>
          <svg width="1580" height="86" viewBox="0 0 1580 86" style="margin-bottom:28px;">
            <path d="M 10 80 L 10 56 Q 10 38 28 38 L 772 38 Q 790 38 790 12 Q 790 38 808 38 L 1552 38 Q 1570 38 1570 56 L 1570 80" fill="none" stroke="#8a8a93" stroke-width="3"/>
          </svg>
          <div style="display:flex;align-items:flex-start;justify-content:center;width:100%;">
            {row_html}
          </div>
          <svg width="1580" height="105" viewBox="0 0 1580 105" style="margin-top:26px;">
            <path d="M 1570 6 L 1570 68 Q 1570 92 1546 92 L 34 92 Q 10 92 10 68 L 10 12" fill="none" stroke="#8a8a93" stroke-width="3"/>
            <polygon points="10,4 2,20 18,20" fill="#8a8a93"/>
          </svg>
          <div style="margin-top:24px;font-size:32px;color:#111111;letter-spacing:-0.015em;">Kết quả phân tích quay lại nuôi bản tóm tắt nghiên cứu tiếp theo</div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 1080), OUT_DIR / fn)
        print("Rendered:", fn)

        # 5. Performance Marketing product visual (1920x1200)
        fn = "grok-bot-for-performance-marketing__02_grokbot_productvisual_1frame_8x5_1920x1200-148a0edd.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        # Crop the 4 bot icons strip from inside the white card (y=360..690)
        bots_strip = img_to_data_uri(im.crop((240, 355, 1680, 690)))
        bg_uri = img_to_data_uri(im)
        bot_cols = [
            ("Fuse", "Giám sát chi tiêu"),
            ("Tally", "Báo cáo Paid Media"),
            ("Leadsworth", "Đánh giá Lead"),
            ("Iris", "Tối ưu quảng cáo"),
        ]
        cols = "".join(
            f'<div style="flex:1;text-align:center;"><div style="font-size:38px;color:#111111;font-weight:500;">{n}</div><div style="margin-top:10px;font-size:22px;color:#52525b;">{r}</div></div>'
            for n, r in bot_cols
        )
        body = f"""
        <div style="position:relative;width:1920px;height:1200px;">
          <img src="{bg_uri}" style="width:1920px;height:1200px;display:block;"/>
          <div style="position:absolute;left:240px;top:240px;width:1440px;height:720px;background:#ffffff;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;">
            <img src="{bots_strip}" style="width:1440px;height:335px;object-fit:contain;margin-top:20px;"/>
            <div style="width:1260px;display:flex;gap:20px;margin-top:18px;">{cols}</div>
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 1200), OUT_DIR / fn)
        print("Rendered:", fn)

        # 6. Post-sales 4 cards
        # 6a. Morning board (1920x1609)
        fn = "grok-bot-for-post-sales__02_02-daily-brief-morning-board-b4eeac95.png"
        body = """
        <div style="width:1920px;height:1609px;background:#ffffff;display:flex;align-items:center;justify-content:center;padding:80px;">
          <div style="width:1280px;background:#ededed;border-radius:36px;padding:56px 64px;color:#171717;font-size:31px;line-height:1.45;letter-spacing:-0.01em;">
            <div style="font-weight:600;margin-bottom:24px;">Bảng điểm buổi sáng — Thứ Ba 15/09</div>
            <div style="font-weight:600;margin-bottom:14px;">Harbor</div>
            <ul style="padding-left:42px;margin-bottom:24px;display:flex;flex-direction:column;gap:10px;">
              <li><b>Cuộc gọi:</b> 9:30 sáng PT họp đồng bộ với đầu mối Maya Chen</li>
              <li><b>Một việc trọng tâm:</b> mang theo lộ trình Atlas Q4 + tài liệu 1 trang (hoặc nói thẳng là sẽ gửi ngay trong hôm nay)</li>
              <li><b>Điểm nghẽn:</b> vẫn còn nợ câu trả lời phi kỹ thuật của Tommy về Bugbot/Agent Desk trước buổi QBR</li>
              <li><b>Cần gửi (1):</b> email cảm ơn &amp; bước tiếp theo cho Maya — Frankie ĐƯỢC PHÉP GỬI NGAY</li>
            </ul>
            <div style="font-weight:600;margin-bottom:14px;">Northwind</div>
            <ul style="padding-left:42px;margin-bottom:24px;display:flex;flex-direction:column;gap:10px;">
              <li><b>Cuộc gọi:</b> đồng bộ nhẹ nếu có trên lịch; không có sự cố gấp</li>
              <li><b>Một việc trọng tâm:</b> giữ trao đổi nhẹ nhàng; chỉ đưa gói Atlas nếu khách chủ động hỏi</li>
              <li><b>Điểm nghẽn:</b> không có</li>
              <li><b>Cần gửi:</b> GIỮ LẠI bản nháp hỏi thăm chưa cần gửi</li>
            </ul>
            <div style="font-weight:600;margin-bottom:14px;">Brightline</div>
            <ul style="padding-left:42px;margin-bottom:28px;display:flex;flex-direction:column;gap:10px;">
              <li><b>Cuộc gọi:</b> hôm nay không có</li>
              <li><b>Một việc trọng tâm:</b> giữ lịch kiểm tra phục hồi; chưa tạo áp lực QBR</li>
              <li><b>Điểm nghẽn:</b> đang chờ xác nhận thứ Tư từ Sam (đang nghỉ phép)</li>
              <li><b>Cần gửi:</b> GIỮ LẠI ghi chú mức độ sử dụng chưa gửi</li>
            </ul>
            <div><b>Danh sách gửi (tối đa 3):</b> Hôm nay chỉ GỬI NGAY cho Maya — đừng xóa hàng chờ của Northwind/Brightline kẻo làm nhiễu bảng theo dõi.</div>
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 1609), OUT_DIR / fn)
        print("Rendered:", fn)

        # 6b. Unfinished promises Gmail drafts (1920x505)
        fn = "grok-bot-for-post-sales__03_03-unfinished-promises-gmail-drafts-56bcd94d.png"
        body = """
        <div style="width:1920px;height:505px;background:#ffffff;display:flex;align-items:center;justify-content:center;">
          <div style="width:1320px;background:#ededed;border-radius:42px;padding:44px 56px;color:#171717;font-size:33px;line-height:1.45;letter-spacing:-0.01em;">
            Đã dựng sẵn các bản nháp Gmail. <b>GỬI NGAY:</b> Harbor &rarr; Maya (Agent Desk + Atlas Q4). <b>GIỮ LẠI:</b> email hỏi thăm Northwind, ghi chú mức dùng Brightline. Kèm 3 bản nháp mô phỏng inbound DEMO SEED. Chưa có gì được gửi đi — duyệt khi bạn sẵn sàng.
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 505), OUT_DIR / fn)
        print("Rendered:", fn)

        # 6c. Friday heatmap (1920x1080)
        fn = "grok-bot-for-post-sales__04_04-friday-dashboard-account-health-heatmap-60ae582c.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        bg_uri = img_to_data_uri(im)
        heatmap_rows = [
            ("Harbor", [(8, "#f87d09"), (9, "#f36120"), (8, "#f87d09"), (9, "#f36120"), (8, "#f87d09")]),
            ("Northwind", [(6, "#fbd124"), (7, "#f9ac0f"), (7, "#f9ac0f"), (8, "#f87d09"), (5, "#ece330")]),
            ("Brightline", [(5, "#ece330"), (6, "#fbd124"), (3, "#bed139"), (6, "#fbd124"), (4, "#d8da35")]),
        ]
        cols_lbl = ["Đa điểm chạm", "Tính năng bật", "Mức dùng tuần", "Sức khỏe đầu mối", "Sẵn sàng mở rộng"]
        rows_html = ""
        for name, vals in heatmap_rows:
            cells = "".join(
                f'<div style="background:{col};height:106px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:500;color:#111111;">{v}</div>'
                for v, col in vals
            )
            rows_html += f"""
            <div style="display:grid;grid-template-columns:165px repeat(5, 1fr);gap:14px;align-items:center;margin-bottom:14px;">
              <div style="text-align:right;font-size:28px;color:#111111;padding-right:10px;">{name}</div>
              {cells}
            </div>"""
        hdr_cells = "".join(f'<div style="text-align:center;font-size:21px;color:#18181b;line-height:1.25;">{c}</div>' for c in cols_lbl)
        body = f"""
        <div style="position:relative;width:1920px;height:1080px;">
          <img src="{bg_uri}" style="width:1920px;height:1080px;display:block;"/>
          <div style="position:absolute;left:240px;top:255px;width:1440px;height:570px;background:#ffffff;border-radius:18px;padding:30px 44px;display:flex;flex-direction:column;justify-content:space-between;">
            <div style="text-align:center;font-size:32px;color:#111111;font-weight:400;">Bản đồ nhiệt sức khỏe tài khoản (mẫu · danh mục FlyLo)</div>
            <div>
              {rows_html}
              <div style="display:grid;grid-template-columns:165px repeat(5, 1fr);gap:14px;margin-top:4px;">
                <div></div>{hdr_cells}
              </div>
            </div>
            <div style="padding:0 55px;">
              <div style="height:26px;border-radius:2px;background:linear-gradient(90deg,#8bb442 0%,#c7d436 25%,#f9dc22 50%,#f8880a 75%,#eb4728 100%);"></div>
              <div style="display:flex;justify-content:space-between;font-size:22px;color:#111111;margin-top:6px;"><span>Thấp</span><span>Cao</span></div>
            </div>
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 1080), OUT_DIR / fn)
        print("Rendered:", fn)

        # 6d. Overwhelmed note (1920x1435)
        fn = "grok-bot-for-post-sales__05_05-account-underwater-overwhelmed-note-90db3843.png"
        body = """
        <div style="width:1920px;height:1435px;background:#ffffff;display:flex;align-items:center;justify-content:center;padding:70px;">
          <div style="width:1300px;background:#ededed;border-radius:36px;padding:52px 60px;color:#171717;font-size:29.5px;line-height:1.45;letter-spacing:-0.01em;">
            <div style="margin-bottom:22px;">Xin lỗi vì bạn đang quá tải. Tặng bạn một câu đùa để bớt căng thẳng:</div>
            <div style="margin-bottom:24px;">Trước đây tôi ghét râu ria lắm... nhưng rồi nó cứ mọc dính lấy tôi.</div>
            <div style="font-weight:600;margin-bottom:14px;">Tình hình tại Harbor</div>
            <ul style="padding-left:40px;margin-bottom:24px;display:flex;flex-direction:column;gap:12px;">
              <li>Agent Desk đã chạy thật ở Trạm 12 — điểm sáng cho QBR; đã chốt trích dẫn phản hồi: <i>“Đội vận hành rất thích tính năng phân loại ticket.”</i></li>
              <li>Yêu cầu trực tiếp từ Maya: thêm seat cho Atlas Q4, và câu trả lời phi kỹ thuật rõ ràng xem trưởng trạm có tự bật rà soát kiểu Bugbot mà không cần kỹ sư hay không (trước QBR).</li>
              <li>Thứ Ba 15/09: họp đồng bộ với Maya. Frankie đã soạn sẵn nháp cảm ơn / bước tiếp theo ở mục GỬI NGAY (chưa gửi).</li>
            </ul>
            <div style="font-weight:600;margin-bottom:14px;">Việc cần làm tiếp</div>
            <ol style="padding-left:40px;margin-bottom:24px;display:flex;flex-direction:column;gap:12px;">
              <li>Hoàn tất hoặc chuyển Frankie tài liệu 1 trang của Agent Desk để Maya không phải hỏi lại trong cuộc gọi.</li>
              <li>Nhắn Tommy (hoặc nhờ tôi nhắn) lấy câu trả lời phi kỹ thuật về Bugbot/Agent Desk — mang vào họp đồng bộ hoặc giữ cho QBR; tuyệt đối không tự bịa trực tiếp.</li>
              <li>Chốt một bước tiếp theo rõ ràng cho Atlas Q4 (phương án, mốc thời gian, hoặc “Tôi sẽ gửi gói đề xuất trước ngày X”) — không nói chung chung vào thứ Ba.</li>
            </ol>
            <div>Đó là toàn bộ việc tồn của Harbor đã được xếp gọn. Mọi thứ khác có thể chờ sau.</div>
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1920, 1435), OUT_DIR / fn)
        print("Rendered:", fn)

        # 7. Engineering tips (1600x1000)
        fn = "grok-bot-for-engineering__08_grok-bot-guides-grok-bot-for-engineering-tips-87fffeec.jpg"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        # Keep the exact left+right blue gradient frame by filling center white card cleanly
        bg_uri = img_to_data_uri(im)
        body = f"""
        <div style="position:relative;width:1600px;height:1000px;">
          <img src="{bg_uri}" style="width:1600px;height:1000px;display:block;"/>
          <div style="position:absolute;left:336px;top:0;width:928px;height:1000px;background:#ffffff;box-shadow:0 12px 48px rgba(0,0,0,0.08);display:flex;flex-direction:column;justify-content:center;padding:50px 72px;">
            <div style="text-align:center;color:#9ca3af;font-size:25px;margin-bottom:38px;">Hôm nay 13:27</div>
            <div style="align-self:flex-end;width:725px;background:#0a0a0a;color:#ffffff;border-radius:36px;padding:42px 46px;font-size:36px;line-height:1.38;letter-spacing:-0.015em;margin-bottom:44px;">
              tác vụ mới: tính năng "chia sẻ thành mẫu bot" trên Grok Bot bản di động đang bị giấu khá kỹ. hãy thêm nút trên thanh công cụ trước menu thêm ở tiêu đề trang thông tin bot, đưa nó ra ngoài menu, và thêm tùy chọn đó vào menu nhấn giữ ở trang chủ.
            </div>
            <div style="display:flex;align-items:center;gap:14px;margin-bottom:32px;">
              <div style="width:62px;height:62px;border-radius:50%;background:#6d5ae6;display:flex;align-items:center;justify-content:center;gap:8px;transform:rotate(-8deg);">
                <div style="width:7px;height:17px;background:#fff;border-radius:4px;"></div>
                <div style="width:7px;height:17px;background:#fff;border-radius:4px;"></div>
              </div>
            </div>
            <div style="display:flex;align-items:center;gap:18px;">
              <div style="width:94px;height:94px;border-radius:50%;border:2px solid #e5e7eb;display:flex;align-items:center;justify-content:center;font-size:48px;color:#111111;">+</div>
              <div style="flex:1;height:94px;border-radius:47px;border:2px solid #e5e7eb;display:flex;align-items:center;justify-content:space-between;padding:0 18px 0 36px;color:#9ca3af;font-size:31px;">
                <span>Nhắn #team-gb-mobile</span>
                <div style="width:66px;height:66px;border-radius:50%;background:#e5e7eb;display:flex;align-items:center;justify-content:center;color:#52525b;font-size:28px;">🎙</div>
              </div>
            </div>
          </div>
        </div>"""
        save_optimized(render_html(page, body, 1600, 1000), OUT_DIR / fn)
        print("Rendered:", fn)

        # 8. Motion god frames (2148x546) - localize corner numbers 1, 2, 3 -> Khung 1, Khung 2, Khung 3
        fn = "designing-grok-bot-with-grok-bot__02_grok-bot-guides-designing-grok-bot-with-grok-bot-motion-god-frames-f42d0711.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        bg_uri = img_to_data_uri(im)
        body = f"""
        <div style="position:relative;width:2148px;height:546px;">
          <img src="{bg_uri}" style="width:2148px;height:546px;display:block;"/>
          <div style="position:absolute;left:14px;top:18px;width:120px;height:36px;background:#f5f5f5;color:#737373;font-size:22px;display:flex;align-items:center;">Khung 1</div>
          <div style="position:absolute;left:720px;top:18px;width:120px;height:36px;background:#f5f5f5;color:#737373;font-size:22px;display:flex;align-items:center;">Khung 2</div>
          <div style="position:absolute;left:1426px;top:18px;width:120px;height:36px;background:#f5f5f5;color:#737373;font-size:22px;display:flex;align-items:center;">Khung 3</div>
        </div>"""
        save_optimized(render_html(page, body, 2148, 546), OUT_DIR / fn)
        print("Rendered:", fn)

        # 9. Figma starter bots (1714x844)
        fn = "designing-grok-bot-with-grok-bot__03_grok-bot-guides-designing-grok-bot-with-grok-bot-figma-starter-bots-f4b010c7.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        # Crop the 13 colored bot icon circles cleanly
        ex_ico = img_to_data_uri(im.crop((692, 92, 766, 166)))
        grid_coords = [
            # row 0
            (60, 345), (475, 345), (890, 345), (1302, 345),
            # row 1
            (60, 512), (475, 512), (890, 512), (1302, 512),
            # row 2
            (60, 680), (475, 680), (890, 680), (1302, 680),
        ]
        starter_cards = [
            ("Bot Chánh văn phòng", "Đọc lịch ngày mai và soạn bản tóm tắt đầu ngày"),
            ("Phân loại Hộp thư", "Sắp xếp email, soạn nháp trả lời, làm nổi bật việc gấp"),
            ("Theo dõi Cam kết", "Ghi nhớ điều bạn đã hứa và điều người khác nợ bạn"),
            ("Ghi chép CRM", "Viết ghi chú cuộc gọi, cập nhật trường, soạn thư nối tiếp"),
            ("Sàng lọc Ứng viên", "Phân loại hồ sơ ứng tuyển mới thành đạt, cân nhắc, loại"),
            ("Nhắc Hóa đơn", "Theo dõi hóa đơn chưa thanh toán, soạn thư nhắc thanh toán"),
            ("Theo dõi Đối thủ", "Giám sát trang web và bảng giá đối thủ, tóm tắt thay đổi"),
            ("Ghi chú Standup", "Đăng bản tổng hợp hằng ngày về việc đã xong và bị chặn"),
            ("Trợ lý Nhập liệu", "Chuyển biên lai, PDF và cổng dữ liệu vào bảng tính..."),
            ("Tổng kết Tuần", "Kéo số liệu tuần trước thành bài tổng hợp kèm bình luận..."),
            ("Làm giàu Danh sách", "Điền thông tin còn thiếu cho mọi danh sách công ty hoặc..."),
            ("Khai thác Phản hồi", "Gom nhóm ticket, cuộc gọi và đánh giá thành các chủ đề..."),
        ]
        cards_html = ""
        for (gx, gy), (ct, cd) in zip(grid_coords, starter_cards):
            ico_uri = img_to_data_uri(im.crop((gx, gy, gx + 70, gy + 70)))
            cards_html += f"""
            <div style="background:#ffffff;border:1px solid #e4e4e7;border-radius:18px;padding:22px 24px;display:flex;align-items:center;gap:18px;height:142px;">
              <img src="{ico_uri}" style="width:62px;height:62px;flex-shrink:0;object-fit:contain;"/>
              <div>
                <div style="font-size:21px;font-weight:500;color:#111111;margin-bottom:5px;">{ct}</div>
                <div style="font-size:17px;line-height:1.35;color:#52525b;">{cd}</div>
              </div>
            </div>"""
        body = f"""
        <div style="width:1714px;height:844px;background:#f4f4f5;padding:24px 38px;display:flex;flex-direction:column;">
          <div style="display:flex;flex-direction:column;align-items:center;margin-bottom:30px;">
            <div style="width:396px;font-size:19px;color:#9ca3af;margin-bottom:8px;">Mẫu</div>
            <div style="width:396px;background:#ffffff;border:1px solid #e4e4e7;border-radius:18px;padding:20px 24px;display:flex;align-items:center;gap:18px;height:136px;">
              <img src="{ex_ico}" style="width:62px;height:62px;flex-shrink:0;object-fit:contain;"/>
              <div>
                <div style="font-size:21px;font-weight:500;color:#111111;margin-bottom:5px;">Tên bot</div>
                <div style="font-size:17px;line-height:1.35;color:#52525b;">Mô tả tối đa 2 dòng chữ, tự cắt gọn nếu dài hơn.</div>
              </div>
            </div>
          </div>
          <div style="font-size:19px;color:#9ca3af;margin-bottom:12px;">Đầu ra của Figma Bro</div>
          <div style="display:grid;grid-template-columns:repeat(4, 1fr);gap:18px;">{cards_html}</div>
        </div>"""
        save_optimized(render_html(page, body, 1714, 844), OUT_DIR / fn)
        print("Rendered:", fn)

        # 10. Figma tools (1932x1046) - patch only the 6 UI strings cleanly
        fn = "designing-grok-bot-with-grok-bot__04_grok-bot-guides-designing-grok-bot-with-grok-bot-figma-tools-2cfc9447.png"
        im = Image.open(ORIG_DIR / fn).convert("RGB")
        bg_uri = img_to_data_uri(im)
        body = f"""
        <div style="position:relative;width:1932px;height:1046px;">
          <img src="{bg_uri}" style="width:1932px;height:1046px;display:block;"/>
          <div style="position:absolute;left:36px;top:40px;width:120px;height:30px;background:#f7f7f7;color:#a1a1aa;font-size:20px;">Cửa sổ</div>
          <div style="position:absolute;left:1184px;top:40px;width:150px;height:30px;background:#f7f7f7;color:#a1a1aa;font-size:20px;">Vùng cuộn</div>
          <div style="position:absolute;left:280px;top:200px;width:600px;height:56px;background:#ffffff;color:#111111;font-size:32px;display:flex;align-items:center;justify-content:center;letter-spacing:-0.02em;">Bạn dùng công cụ nào mỗi ngày?</div>
          <div style="position:absolute;left:466px;top:292px;width:150px;height:28px;background:#f2f2f2;color:#a1a1aa;font-size:17px;display:flex;align-items:center;">Tìm kiếm</div>
          <div style="position:absolute;left:432px;top:708px;width:308px;height:40px;background:#0a0a0a;border-radius:999px;color:#ffffff;font-size:17px;font-weight:500;display:flex;align-items:center;justify-content:center;">Tiếp theo</div>
          <div style="position:absolute;left:432px;top:760px;width:308px;height:40px;background:#f4f4f5;border-radius:999px;color:#18181b;font-size:17px;font-weight:500;display:flex;align-items:center;justify-content:center;">Quay lại</div>
        </div>"""
        save_optimized(render_html(page, body, 1932, 1046), OUT_DIR / fn)
        print("Rendered:", fn)

        browser.close()

    # 11. GIF
    process_gif()
    print("\nStream A & C complete! Total files in OUT_DIR:", len(list(OUT_DIR.glob("*"))))


if __name__ == "__main__":
    main()
