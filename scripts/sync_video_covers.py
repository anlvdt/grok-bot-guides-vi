#!/usr/bin/env python3
"""Copy each episode's Vietnamese cover art from the dubbing pipeline into docs/assets/video-covers/.

Source: <AUTOPILOT_DIR>/<job_id>/artwork/cover-landscape.jpg (job_id from content_vi/site_meta_vi.json).
Output: docs/assets/video-covers/<ep>.jpg resized to 960x540, plus <ep>-480.jpg for phones.
Re-run after the pipeline re-renders a cover, then run build_site.py.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
AUTOPILOT_DIR = Path(os.environ.get("AUTOPILOT_DIR", Path.home() / "Documents/Codex/Long-Tieng-Autopilot"))
OUT = ROOT / "docs" / "assets" / "video-covers"


def main() -> int:
    meta = json.loads((ROOT / "content_vi" / "site_meta_vi.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    missing = []
    for cm in meta["categories"].values():
        for v in cm.get("watch_videos_vi", []):
            src = AUTOPILOT_DIR / v.get("job_id", "") / "artwork" / "cover-landscape.jpg"
            if not v.get("job_id") or not src.exists():
                missing.append(v["ep"])
                continue
            with Image.open(src) as im:
                im = im.convert("RGB")
                for width, suffix in ((960, ""), (480, "-480")):
                    out = OUT / f"{v['ep'].lower()}{suffix}.jpg"
                    im.resize((width, width * 9 // 16), Image.LANCZOS).save(out, "JPEG", quality=82, optimize=True, progressive=True)
            print(f"{v['ep']}: {src}")
    if missing:
        print("No cover found for:", ", ".join(missing), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
