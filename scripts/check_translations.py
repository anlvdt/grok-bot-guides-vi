#!/usr/bin/env python3
"""Verify 100% completeness and structural parity of translated content_vi/guides/*.json."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN_DIR = ROOT / "source" / "en"
VI_DIR = ROOT / "content_vi" / "guides"

VIET_DIACRITICS = re.compile(
    r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ"
    r"ÀÁẠẢÃÂẦẤẬẨẪĂẰẮẶẲẴÈÉẸẺẼÊỀẾỆỂỄÌÍỊỈĨÒÓỌỎÕÔỒỐỘỔỖƠỜỚỢỞỠÙÚỤỦŨƯỪỨỰỬỮỲÝỴỶỸĐ]"
)


def main() -> None:
    en_files = sorted(EN_DIR.glob("*.json"))
    assert len(en_files) == 19, f"Expected 19 source files, got {len(en_files)}"

    missing = []
    errors = []
    warnings = []

    for ef in en_files:
        vf = VI_DIR / ef.name
        if not vf.exists():
            missing.append(ef.name)
            continue
        en = json.loads(ef.read_text(encoding="utf-8"))
        try:
            vi = json.loads(vf.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{ef.name}: invalid JSON ({e})")
            continue

        eb = en.get("blocks", [])
        vb = vi.get("blocks", [])
        if len(eb) != len(vb):
            errors.append(f"{ef.name}: block count mismatch en={len(eb)} vs vi={len(vb)}")
            continue

        for i, (b1, b2) in enumerate(zip(eb, vb)):
            if b1.get("type") != b2.get("type"):
                errors.append(f"{ef.name} block {i}: type mismatch {b1.get('type')} vs {b2.get('type')}")
            t = b2.get("type")
            if t in ("heading", "paragraph", "blockquote"):
                txt = b2.get("text", "")
                if len(txt) > 80 and not VIET_DIACRITICS.search(txt):
                    warnings.append(f"{ef.name} block {i} ({t}): no Vietnamese diacritics -> {txt[:80]!r}")
            elif t == "list":
                for j, it in enumerate(b2.get("items", [])):
                    txt = it.get("text", "")
                    if len(txt) > 80 and not VIET_DIACRITICS.search(txt):
                        warnings.append(f"{ef.name} block {i} list[{j}]: no Vietnamese diacritics -> {txt[:80]!r}")
            elif t == "image":
                if not b2.get("alt"):
                    warnings.append(f"{ef.name} block {i} image: empty alt")
            elif t == "video":
                if not (b2.get("caption_vi") or b2.get("description_vi")):
                    warnings.append(f"{ef.name} block {i} video: missing caption_vi/description_vi")

    print(f"Checked {len(en_files)} guides:")
    print(f"  Missing: {len(missing)} {missing}")
    print(f"  Errors: {len(errors)}")
    for e in errors:
        print("   ERR:", e)
    print(f"  Warnings: {len(warnings)}")
    for w in warnings[:30]:
        print("   WARN:", w)

    if missing or errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
