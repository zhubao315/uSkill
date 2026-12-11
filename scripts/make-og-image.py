#!/usr/bin/env python3
"""Render the 1200x630 Open Graph card (deterministic, PIL only).

Output: docs/assets/images/og-card.png (committed; CI never renders ad hoc).
Re-run after changing the tagline, then commit the PNG.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets" / "images" / "og-card.png"
W, H = 1200, 630

NAVY = (11, 29, 51)
TEAL = (0, 194, 203)
WHITE = (255, 255, 255)
MUTED = (159, 179, 200)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def main() -> int:
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # bottom accent bar
    d.rectangle([0, H - 14, W, H], fill=TEAL)
    # wordmark
    f_title = ImageFont.truetype(FONT_BOLD, 96)
    f_tag = ImageFont.truetype(FONT_CJK, 34)
    f_kick = ImageFont.truetype(FONT_BOLD, 30)
    d.text((80, 180), "uSkill", font=f_title, fill=WHITE)
    d.text((82, 320), "个人 Skill 工作台", font=f_kick, fill=TEAL)
    d.text((80, 390), "开放标准 · 受治理运行时 · 证据化评测", font=f_tag, fill=MUTED)
    d.text((80, 450), "个人技能库 · 每周自动同步 · 本地工作台", font=f_tag, fill=MUTED)
    img.save(OUT)
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
