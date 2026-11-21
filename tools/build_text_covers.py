"""Draw typographic cover images for highlight cards that don't have photos yet.

Usage (from the repo root):
    python tools/build_text_covers.py

Writes assets/src/posts/cover-KEY.png (1600x1040, the 800x520 card ratio at 2x).
tools/build_post_photos.py then lists each file in ORDER, so it becomes the card cover.
When real event photos arrive, add them to ORDER for that key and drop the cover.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "src" / "posts"
DISPLAY = str(ROOT / "assets" / "fonts" / "bricolage-grotesque-latin.woff2")
MONO = str(ROOT / "assets" / "fonts" / "geist-mono-latin.woff2")

INK, INK_3, BONE, MUTE, SIGNAL = "#07090c", "#121820", "#ece8df", "#959ea8", "#d4ff3a"

COVERS = {
    "deepday": {"tag": "1st place  ·  $40K", "title": "Illuminate", "sub": "DEEP Day Global Innovation Challenge", "foot": "DSU College of Business  ·  Barclays  ·  Fall 2026"},
    "harvest": {"tag": "1st place", "title": "HARVEST", "sub": "MS-CC Data to Harvest Hackathon", "foot": "Delaware State University  ·  Oct 2026"},
}

W, H = 1600, 1040


def brackets(d, box, length=70, width=6, color=SIGNAL):
    x0, y0, x1, y1 = box
    for (x, y, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x1, y1, -1, -1), (x0, y1, 1, -1)]:
        d.line([(x, y), (x + dx * length, y)], fill=color, width=width)
        d.line([(x, y), (x, y + dy * length)], fill=color, width=width)


def grid(d, step=80):
    for x in range(0, W, step):
        d.line([(x, 0), (x, H)], fill=INK_3, width=1)
    for y in range(0, H, step):
        d.line([(0, y), (W, y)], fill=INK_3, width=1)


def build(key, c):
    im = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(im)
    grid(d)
    brackets(d, (110, 110, W - 110, H - 110))
    tag = ImageFont.truetype(MONO, 40)
    title = ImageFont.truetype(DISPLAY, 210)
    title.set_variation_by_axes([96, 700])  # axes: optical size, weight
    sub = ImageFont.truetype(DISPLAY, 64)
    sub.set_variation_by_axes([48, 500])
    foot = ImageFont.truetype(MONO, 32)

    # tag chip
    tx, ty = 200, 230
    tw = d.textlength(c["tag"], font=tag)
    d.rectangle([tx - 18, ty - 14, tx + tw + 18, ty + 58], fill=SIGNAL)
    d.text((tx, ty), c["tag"], font=tag, fill=INK)

    d.text((190, 360), c["title"], font=title, fill=BONE)
    d.text((200, 640), c["sub"], font=sub, fill=BONE)
    d.text((200, 820), c["foot"], font=foot, fill=MUTE)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"cover-{key}.png"
    im.save(path, optimize=True)
    print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    for k, c in COVERS.items():
        build(k, c)
