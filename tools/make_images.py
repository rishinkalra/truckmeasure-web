#!/usr/bin/env python3
"""Makes the site's images from the Truck Measure app repo: icons, phone screens and the social card.
  python3 tools/make_images.py [path to the app repo]
Screens come from the app's store/raw/ (simulator demo mode, 1320 x 2868)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

APP = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Projects/Truck Dimensions App")
IMG = Path(__file__).resolve().parent.parent / "docs/img"
INK, WHITE, GREY, YELLOW = (27, 30, 35), (248, 248, 246), (176, 182, 192), (255, 214, 10)


def sf(size, weight):
    f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", size)
    f.set_variation_by_axes([100, min(96, size), 400, weight])
    return f


def mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


icon = Image.open(APP / "TruckMeasure/Assets.xcassets/AppIcon.appiconset/icon-1024.png").convert("RGB")
for name, side in [("icon.png", 512), ("apple-touch-icon.png", 180), ("favicon-48.png", 48)]:
    icon.resize((side, side), Image.LANCZOS).save(IMG / name)
for name in ["result", "height", "corner2", "corner3", "home"]:
    shot = Image.open(APP / f"store/raw/{name}.png").convert("RGB")
    shot.resize((600, 1304), Image.LANCZOS).save(IMG / f"{name}.jpg", quality=84, optimize=True)

og = Image.new("RGB", (1200, 630), INK)
d = ImageDraw.Draw(og)
og.paste(icon.resize((112, 112), Image.LANCZOS), (64, 64), mask((112, 112), 25))
for i, (line, colour) in enumerate([("Know your truck's", WHITE), ("height before", WHITE), ("the bridge.", YELLOW)]):
    d.text((64, 222 + i * 68), line, font=sf(58, 760), fill=colour)
d.text((64, 460), "Height, width and length with", font=sf(28, 450), fill=GREY)
d.text((64, 498), "your iPhone camera.", font=sf(28, 450), fill=GREY)
d.text((64, 556), "Truck Measure", font=sf(28, 700), fill=WHITE)
for i, name in enumerate(["height", "result"]):
    shot = Image.open(APP / f"store/raw/{name}.png").convert("RGB").resize((270, 587), Image.LANCZOS)
    og.paste(shot, (650 + i * 262, 56 + i * 40), mask(shot.size, 34))
og.save(IMG / "og.jpg", quality=86)
print("images written to", IMG)
