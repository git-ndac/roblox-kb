"""Shrink a saved screenshot into a small JPEG for the games reference folder.

  python shrink_shots.py <png> <slug> <name> [--crop X0 Y0 X1 Y1] [--blur X0 Y0 X1 Y1 ...] [--out DIR]

Writes games/img/<slug>/<name>.jpg (or DIR/<name>.jpg): at most 960 px wide, JPEG quality 80, stepping
quality down to 60 and then width down to 800 and 640 until the file is at most 200 KB. --crop takes pixel
coordinates in the source image, for cutting away chat, usernames or overlays before shrinking. --blur (repeatable)
hides a box, such as a leaderboard of player names, so it can't be read; it uses source coordinates, applied before --crop.
Never deletes or changes the source file. Needs Pillow (python -m pip install --user pillow).
"""
import argparse
import io
import sys
from pathlib import Path

from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
MAX_BYTES = 200_000
WIDTHS = (960, 800, 640)
QUALITIES = (80, 72, 65, 60)


def encode(image: Image.Image) -> tuple[bytes, int, int]:
    for width in WIDTHS:
        copy = image.copy()
        copy.thumbnail((width, width * 4))  # keeps aspect ratio; never enlarges
        for quality in QUALITIES:
            buffer = io.BytesIO()
            copy.save(buffer, "JPEG", quality=quality, optimize=True, progressive=True)
            if buffer.tell() <= MAX_BYTES:
                return buffer.getvalue(), copy.width, quality
    return buffer.getvalue(), copy.width, quality


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("png", type=Path)
    parser.add_argument("slug")
    parser.add_argument("name", help="for example 01-hud")
    parser.add_argument("--crop", type=int, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--blur", type=int, nargs=4, action="append", default=[], metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--out", type=Path, help="folder to write to instead of img/<slug>")
    args = parser.parse_args()

    with Image.open(args.png) as source:
        image = source.convert("RGB")
    for box in args.blur:
        x0, y0, x1, y1 = box
        if not (0 <= x0 < x1 <= image.width and 0 <= y0 < y1 <= image.height):
            print(f"blur {box} is outside the {image.width}x{image.height} image", file=sys.stderr)
            return 2
        region = image.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(radius=max(6, (y1 - y0) // 25)))
        image.paste(region, (x0, y0))
    if args.crop:
        x0, y0, x1, y1 = args.crop
        if not (0 <= x0 < x1 <= image.width and 0 <= y0 < y1 <= image.height):
            print(f"crop {args.crop} is outside the {image.width}x{image.height} image", file=sys.stderr)
            return 2
        image = image.crop((x0, y0, x1, y1))

    data, width, quality = encode(image)
    folder = args.out or HERE / "img" / args.slug
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{args.name}.jpg"
    target.write_bytes(data)
    status = "ok" if len(data) <= MAX_BYTES else "OVER LIMIT"
    print(f"{target} {width}px q{quality} {len(data) // 1024} KB {status}")
    return 0 if status == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
