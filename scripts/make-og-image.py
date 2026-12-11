#!/usr/bin/env python3
"""Render the 1200x630 Open Graph card (deterministic, PIL only).

Output: docs/assets/images/og-card.png (committed; CI never renders ad hoc).
Re-run after changing the tagline or brand colors, then commit the PNG.
Brand: Engineering Blue #005FB8 · Intelligent Teal #00C2CB · Activation
Orange #FF8C00 on a deep-navy field, matching the docs header chrome.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets" / "images" / "og-card.png"
W, H = 1200, 630

NAVY = (11, 29, 51)
BLUE = (0, 95, 184)
TEAL = (0, 194, 203)
ORANGE = (255, 140, 0)
WHITE = (255, 255, 255)
MUTED = (159, 179, 200)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_CJK_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def h_gradient(size: tuple[int, int], c1: tuple[int, int, int], c2: tuple[int, int, int]):
    """Horizontal gradient built as a 1px strip then stretched (fast)."""
    from PIL import Image

    w, h = size
    strip = Image.new("RGB", (w, 1))
    px = strip.load()
    for i in range(w):
        t = i / max(w - 1, 1)
        px[i, 0] = tuple(int(c1[j] + (c2[j] - c1[j]) * t) for j in range(3))
    return strip.resize((w, h))


def main() -> int:
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (W, H), NAVY)

    # Ambient glows: teal top-left, blue right (mirrors the hero CSS).
    glow = Image.new("RGB", (W, H), NAVY)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-300, -260, 620, 260], fill=(16, 52, 82))
    gd.ellipse([700, -160, 1500, 420], fill=(13, 44, 76))
    img = Image.blend(img, glow, 0.55)

    d = ImageDraw.Draw(img)

    # Bottom accent bar: blue → teal gradient.
    bar = h_gradient((W, 14), BLUE, TEAL)
    img.paste(bar, (0, H - 14))

    # Brand mark: gradient squircle + white S + orange live-dot (logo.svg).
    mark = h_gradient((150, 150), BLUE, TEAL)
    mask = Image.new("L", (150, 150), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 149, 149], radius=34, fill=255)
    img.paste(mark, (80, 120), mask)
    f_mark = ImageFont.truetype(FONT_BOLD, 84)
    d.text((113, 138), "S", font=f_mark, fill=WHITE)
    d.ellipse([196, 236, 232, 272], fill=ORANGE, outline=WHITE, width=4)

    # Wordmark + taglines.
    f_title = ImageFont.truetype(FONT_BOLD, 92)
    f_kick = ImageFont.truetype(FONT_CJK_BOLD, 30)
    f_tag = ImageFont.truetype(FONT_CJK, 32)
    d.text((80, 330), "uSkill", font=f_title, fill=WHITE)
    d.text((82, 452), "个人 Skill 工作台", font=f_kick, fill=TEAL)
    d.text((80, 508), "开放标准 · 受治理运行时 · 证据化评测", font=f_tag, fill=MUTED)

    img.save(OUT)
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
