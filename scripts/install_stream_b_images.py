#!/usr/bin/env python3
"""Install all 40 Stream B localized UI screenshots, patch minor typos, and re-render the 4 gradient heroes cleanly."""

from __future__ import annotations

import base64
import io
import json
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BRAIN = Path("/Users/anle/.gemini/antigravity/brain/e6366b17-c9b6-4c8b-8afc-c4367b9fd6cf")
OUT_DIR = ROOT / "docs" / "assets" / "images"
MANIFEST = json.loads((ROOT / "source" / "image_manifest.json").read_text(encoding="utf-8"))

STREAM_B_MAP = {
    "grok-bot-101__02": "grok_bot_101_02_cloud_computer_vi_v2_1795884908785.jpg",
    "grok-bot-101__03": "grok_bot_101_anatomy_vi_v2_1795884912352.jpg",
    "grok-bot-101__04": "grok_bot_101_settings_vi_v3_1795884924562.jpg",
    "grok-bot-101__05": "grok_bot_101_routines_vi_v3_1795884930402.jpg",
    "grok-bot-101__06": "grok_bot_101_permissions_vi_v3_1795884924318.jpg",
    "grok-bot-101__07": "grok_bot_101_07_vi_1795884891183.jpg",
    "grok-bot-101__08": "grok_bot_101_crm_vi_1795884928200.jpg",
    "grok-bot-101__09": "grok_bot_101_09_grok_bot_guides_grok_bot_101_arnold_51588c2d_vi_1795884935573.jpg",
    "grok-bot-101__10": "grok_bot_101_outer_loop_vi_v3_1795884981726.jpg",
    "grok-bot-101__11": "grok_bot_101_search_vi_v3_1795884975627.jpg",
    "templates-for-grok-bot__02": "templates_for_grok_bot_02_vi_1795884933750.jpg",
    "templates-for-grok-bot__03": "templates_for_grok_bot_03_vi_v2_1795884957482.jpg",
    "templates-for-grok-bot__04": "templates_for_grok_bot_details_vi_v2_1795884995559.jpg",
    "templates-for-grok-bot__05": "grok_bot_team_modal_vi_1795884973301.jpg",
    "templates-for-grok-bot__06": "templates_for_grok_bot_06_copy_link_vi_v2_1795884994591.jpg",
    "templates-for-grok-bot__07": "templates_for_grok_bot_07_vi_1795884979046.jpg",
    "templates-for-grok-bot__08": "grok_bot_add_bot_vi_v2_1795885005748.jpg",
    "how-i-run-multiple-teams-of-grok-bots__01": "grok_bot_guides_02_channel_vi_1795885030305.jpg",
    "how-i-run-multiple-teams-of-grok-bots__02": "roster_vi_1795885027826.jpg",
    "how-i-run-multiple-teams-of-grok-bots__03": "grok_bot_projects_vi_1795885034069.jpg",
    "how-i-run-multiple-teams-of-grok-bots__04": "grok_bot_guides_05_tasks_vi_1795885032806.jpg",
    "grok-bot-for-engineering__02": "grok_bot_for_engineering_engineer_bots_vi_v2_1795885055874.jpg",
    "grok-bot-for-engineering__03": "grok_bot_for_engineering_03_vi_clean_1795885171279.jpg",
    "grok-bot-for-engineering__04": "grok_bot_engineering_notion_db_vi_1795885158686.jpg",
    "grok-bot-for-engineering__05": "grok_bot_for_engineering_05_vi_v2_1795885047201.jpg",
    "grok-bot-for-engineering__06": "grok_bot_for_engineering_jenny_vi_v2_1795885174876.jpg",
    "grok-bot-for-engineering__07": "grok_bot_for_engineering_07_vi_1795885156267.jpg",
    "grok-bot-for-linear__02": "grok_bot_for_linear_launch_blue2_vi_1795885164684.jpg",
    "grok-bot-for-linear__03": "grok_bot_linear_vi_03_1795885163464.jpg",
    "grok-bot-for-mobile-app-development__01": "grok_bot_mobile_handoff_chat_vi_1795885169240.jpg",
    "grok-bot-for-pms__01": "grok_bot_plugins_modal_vi_1795885169472.jpg",
    "grok-bot-for-gtm__01": "grok_bot_for_gtm_02_computer_vi_v2_1795885175988.jpg",
    "grok-bot-for-gtm__02": "grok_bot_for_gtm_05_daily_prep_vi_v2_1795885190476.jpg",
    "grok-bot-for-support__02": "grok_bot_for_support_authorize_vi_1795885204994.jpg",
    "grok-bot-for-support__03": "stripe_oauth_cursor_vi_1795885201242.jpg",
    "grok-bot-for-support__04": "grok_bot_for_support_release_tracking_vi_v3_1795885267626.jpg",
    "grok-bot-for-support__05": "grok_bot_for_support_churn_vi_1795885214645.jpg",
    "grok-bot-for-support__06": "grok_bot_for_support_refunds_vi_v2_1795885227012.jpg",
    "grok-bot-for-support__07": "grok_bot_reporting_vi_1795885214491.jpg",
    "grok-bot-for-support__08": "grok_bot_for_support_08_routine_vi_1795885218093.jpg",
}

CLEAN_GRADIENT_HEROES = [
    ("grok-bot-101__01_grok-bot-guides-grok-bot-101-hero-7d861d71.jpg", "grok_bot_101_clean_bg_v2_1795885322397.jpg", "Grok Bot 101", "Cẩm nang nhập môn", 1600, 840),
    ("templates-for-grok-bot__01_grok-bot-guides-templates-for-grok-bot-hero-71ea0009.jpg", "templates_for_grok_bot_clean_bg_1795885310692.jpg", "Mẫu Bot<br>cho Grok Bot", "", 1600, 840),
    ("grok-bot-for-engineering__01_grok-bot-guides-grok-bot-for-engineering-hero-dc639380.jpg", "grok_bot_for_engineering_hero_clean_bg_1795885308931.jpg", "Grok Bot<br>cho Kỹ thuật", "", 1600, 840),
    ("grok-bot-for-support__01_grok-bot-guides-grok-bot-for-support-hero-5af928c1.jpg", "grok_bot_for_support_hero_clean_bg_1795885317537.jpg", "Grok Bot cho<br>Hỗ trợ khách hàng", "", 1600, 840),
]

FONT_LINK = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">'


def to_uri(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def main() -> None:
    by_id = {x["id"]: x for x in MANIFEST}

    # 1. Install all 40 Stream B images cleanly
    for img_id, src_name in STREAM_B_MAP.items():
        item = by_id[img_id]
        src_path = BRAIN / src_name
        assert src_path.exists(), f"Missing artifact: {src_path}"
        dest_path = OUT_DIR / item["out_filename"]
        im = Image.open(src_path).convert("RGB")
        # Resize proportionally to max width 1920 (preserving aspect cleanly without distortion)
        target_w = min(1920, max(item["width"], 1200) if item["width"] < 1200 else item["width"])
        if im.width != target_w:
            nh = int(round(im.height * target_w / im.width))
            im = im.resize((target_w, nh), Image.Resampling.LANCZOS)
        if dest_path.suffix.lower() in (".jpg", ".jpeg"):
            im.save(dest_path, format="JPEG", quality=90, optimize=True)
        else:
            im.save(dest_path, format="PNG", optimize=True)
    print(f"Installed {len(STREAM_B_MAP)} Stream B images.")

    # 2. Render 4 clean gradient heroes + patch grok-bot-101__05 Instruction box with Playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(device_scale_factor=1)

        for out_fn, bg_name, title_html, sub_html, w, h in CLEAN_GRADIENT_HEROES:
            bg = Image.open(BRAIN / bg_name).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
            bg_uri = to_uri(bg)
            font_px = int(round(h * 0.115)) if "<br>" not in title_html else int(round(h * 0.10))
            sub_block = f'<div style="margin-top:18px;font-size:{int(h*0.042)}px;font-weight:400;color:rgba(255,255,255,0.82);">' + sub_html + '</div>' if sub_html else ""
            doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"/>{FONT_LINK}
            <style>*{{box-sizing:border-box;margin:0;padding:0}}body{{width:{w}px;height:{h}px;overflow:hidden;font-family:'Be Vietnam Pro',sans-serif}}</style>
            </head><body>
            <div style="position:relative;width:{w}px;height:{h}px;">
              <img src="{bg_uri}" style="width:100%;height:100%;object-fit:cover;display:block;"/>
              <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px;">
                <div style="color:#ffffff;font-size:{font_px}px;font-weight:400;line-height:1.15;letter-spacing:-0.03em;text-shadow:0 2px 24px rgba(0,0,0,0.22);">{title_html}</div>
                {sub_block}
              </div>
            </div></body></html>"""
            page.set_viewport_size({"width": w, "height": h})
            page.set_content(doc, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            png = page.screenshot(type="png")
            Image.open(io.BytesIO(png)).convert("RGB").save(OUT_DIR / out_fn, format="JPEG", quality=90, optimize=True)
            print("Re-rendered clean gradient hero:", out_fn)

        # Patch minor typo in grok-bot-101__05 Instruction box cleanly
        r_item = by_id["grok-bot-101__05"]
        r_path = OUT_DIR / r_item["out_filename"]
        rim = Image.open(r_path).convert("RGB")
        rw, rh = rim.size
        r_uri = to_uri(rim)
        doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"/>{FONT_LINK}
        <style>*{{box-sizing:border-box;margin:0;padding:0}}body{{width:{rw}px;height:{rh}px;overflow:hidden;font-family:'Be Vietnam Pro',-apple-system,sans-serif}}</style>
        </head><body>
        <div style="position:relative;width:{rw}px;height:{rh}px;">
          <img src="{r_uri}" style="width:100%;height:100%;display:block;"/>
          <div style="position:absolute;left:73.4%;top:30.6%;width:23.0%;height:18.2%;background:#ffffff;border:1px solid #d4d4d8;border-radius:8px;padding:10px 14px;color:#111111;font-size:13.5px;line-height:1.38;">
            <div style="margin-bottom:9px;">Bạn là trinh sát Tech Demos của Matt. Chạy quy trình bookmark X &rarr; prompt demo hằng ngày trong tuần.</div>
            <div>Mục tiêu: tìm MỘT công nghệ mới từ bookmark X đáng làm demo nhỏ, soạn prompt xin duyệt rồi dừng lại. Không dựng gì cho tới khi Matt duyệt.</div>
          </div>
          <div style="position:absolute;left:45.5%;top:27.3%;width:9%;height:2.2%;background:#ffffff;color:#8e8e93;font-size:13px;display:flex;align-items:center;justify-content:center;">Hôm nay 13:45</div>
        </div></body></html>"""
        page.set_viewport_size({"width": rw, "height": rh})
        page.set_content(doc, wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        png = page.screenshot(type="png")
        Image.open(io.BytesIO(png)).convert("RGB").save(r_path, format="JPEG", quality=90, optimize=True)
        print("Patched grok-bot-101__05 cleanly.")

        browser.close()

    # 3. Verify 66/66 images exist and open with Pillow
    missing = []
    for x in MANIFEST:
        p = OUT_DIR / x["out_filename"]
        if not p.exists() or p.stat().st_size == 0:
            missing.append(x["out_filename"])
        else:
            with Image.open(p) as im:
                im.verify()
    print(f"FINAL CHECK: {len(MANIFEST) - len(missing)}/{len(MANIFEST)} valid localized images in {OUT_DIR}")
    if missing:
        raise SystemExit(f"Missing: {missing}")


if __name__ == "__main__":
    main()
