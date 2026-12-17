#!/usr/bin/env python3
"""Typeset a transparent PNG for a 3:4 miniature atlas cover. No network I/O."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
import re
import unicodedata

from fontTools.ttLib import TTFont, TTLibError
from PIL import Image, ImageDraw, ImageFont


def line(value):
    value = unicodedata.normalize("NFC", value).strip()
    if not value or len(value) > 128 or not value.isprintable():
        raise ValueError("Use one short, printable line for each label.")
    return value


def coordinate(value, latitude):
    """Use signed decimal degrees and avoid falsely assigning zero a hemisphere."""
    try:
        point = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Enter decimal degrees, e.g. -33.8688.") from exc
    limit = 90 if latitude else 180
    if not point.is_finite() or not -limit <= point <= limit:
        raise ValueError(f"Expected a coordinate between {-limit} and {limit}.")
    if point == 0:
        return "0.00°"
    degree = abs(point).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if not degree:
        raise ValueError("Point is too close to the equator or prime meridian for two decimals.")
    direction = ("NS" if latitude else "EW")[int(point < 0)]
    return f"{degree}°{direction}"


def geometry(value):
    if not re.fullmatch(r"[0-9]{2,5}x[0-9]{2,5}", value):
        raise ValueError("Use WIDTHxHEIGHT; for example 1536x2048.")
    w, h = map(int, value.split("x"))
    if w * 4 != h * 3 or not 300 <= w <= 6000:
        raise ValueError("Canvas must be 3:4, 300–6000 pixels wide. Do not stretch the art.")
    return w, h


def face(spec, text):
    """Read a single font, or a face within a .ttc/.otc via PATH#INDEX."""
    path, sep, index = spec.rpartition("#")
    path, index = (path, int(index)) if sep and index.isdigit() else (spec, 0)
    with TTFont(path, fontNumber=index, lazy=True) as font:
        cmap = font.getBestCmap() or {}
        missing = sorted({c for c in text if cmap.get(ord(c), ".notdef") == ".notdef"})
        if missing:
            raise ValueError(f"{path} lacks glyphs for {''.join(missing)!r}. Select another font.")
    return path, index


def fit(spec, text, width, maximum, minimum, height):
    path, index = face(spec, text)
    for size in range(round(maximum), round(minimum) - 1, -1):
        font = ImageFont.truetype(path, size, index=index)
        x0, y0, x1, y1 = font.getbbox(text)
        if x1 - x0 <= width and y1 - y0 <= height:
            return font, (x0, y0, x1, y1)
    raise ValueError(f"No safe fit for {text!r}. Rebalance the layout without truncating it.")


def layer(size, title, name, lat, lon, note, title_font, latin_font, note_font, ink="#1f3536"):
    w, h = geometry(size)
    title, name, note = map(line, (title, name, note))
    data = f"{name}   {coordinate(lat, True)}  {coordinate(lon, False)}"
    if not re.fullmatch("#[0-9a-fA-F]{6}", ink):
        raise ValueError("Use a six-digit hex ink colour, e.g. '#1f3536'.")
    result = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(result)
    edge, top = round(.065 * w), round(.052 * h)

    def put(text, spec, box_width, high, low, x, y, bottom_right=False, baseline=None):
        font, (l, t, r, b) = fit(spec, text, box_width * w, high * w, low * w, high * w * 1.15)
        # Align to the actual ink, not the side bearings or the advance width.
        mask = font.getmask(text).getbbox()
        if mask is None:
            raise ValueError("Font rendered a blank label.")
        left, top, right, bottom = mask
        px = x - l - (right if bottom_right else left)
        py = y - t - (bottom if bottom_right else top)
        if baseline is not None:
            py = max(py, baseline - font.getmetrics()[0])
        draw.text((px, py), text, font=font, fill=ink)
        return py + t + bottom

    base = put(title, title_font, .76, .126, .050, edge, top)
    put(data, latin_font, .85, .022, .016, edge, base + round(w * .019),
        baseline=top + round(w * .160))
    put(note, note_font, .65, .034, .023, w - edge, h - round(.043 * h), bottom_right=True)
    return result, (title, data, note)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ("size", "title", "name", "lat", "lon", "note", "title-font", "latin-font", "note-font"):
        ap.add_argument("--" + key, required=True)
    ap.add_argument("--ink", default="#1f3536")
    ap.add_argument("--out", required=True, type=Path, help="New, transparent PNG; never overwrites.")
    args = vars(ap.parse_args())
    out = args.pop("out")
    try:
        if out.suffix.lower() != ".png":
            raise ValueError("Use a .png destination.")
        image, labels = layer(**args)
        with out.open("xb") as stream:
            image.save(stream, format="PNG")
    except (OSError, ValueError, TTLibError, InvalidOperation) as exc:
        ap.error(str(exc))
    print(*labels, f"{out}: {image.width} x {image.height} px · transparent type only", sep="\n")


if __name__ == "__main__":
    main()
