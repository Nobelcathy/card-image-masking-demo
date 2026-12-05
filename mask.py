"""Mask payment card details in an image. Learning demo: use dummy data only."""
import argparse
import re
from collections import Counter

import pytesseract
from PIL import Image, ImageDraw

PAN = re.compile(r"(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)")
EXPIRY = re.compile(r"(?<![\d/])(?:0[1-9]|1[0-2])/(?:\d{4}|\d{2})(?![\d/])")
CVV = re.compile(
    r"\b(?:CVV2?|CVC2?|CVWV|CVW|CWW)\b\s*[:\-]?\s*(\d{3,4})(?!\d)",
    re.IGNORECASE
)


def luhn_valid(number: str) -> bool:
    """Return True if the digits pass the Luhn checksum used by card numbers."""
    total = 0
    for i, ch in enumerate(reversed(number)):
        d = int(ch)
        if i % 2:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


def find_sensitive(line: str):
    """Return (kind, start, end) for each sensitive value in a line of text."""
    hits = [("card_number", *m.span()) for m in PAN.finditer(line)
            if luhn_valid(re.sub(r"\D", "", m.group()))]
    hits += [("expiry", *m.span()) for m in EXPIRY.finditer(line)]
    hits += [("cvv", *m.span(1)) for m in CVV.finditer(line)]
    return hits


def ocr_lines(image):
    """Group OCR words into lines as lists of (text, box)."""
    data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
    lines = {}
    for i, text in enumerate(data["text"]):
        if not text.strip():
            continue
        key = (data["block_num"][i], data["par_num"][i], data["line_num"][i])
        x, y = data["left"][i], data["top"][i]
        box = (x, y, x + data["width"][i], y + data["height"][i])
        lines.setdefault(key, []).append((text, box))
    return list(lines.values())


def mask_image(image):
    """Return a masked copy of the image and a count of masked items by type."""
    result = image.convert("RGB")
    draw = ImageDraw.Draw(result)
    counts = Counter()
    for words in ocr_lines(result.copy()):
        line = " ".join(text for text, _ in words)
        for kind, start, end in find_sensitive(line):
            counts[kind] += 1
            pos = 0
            for text, (x0, y0, x1, y1) in words:
                if pos < end and pos + len(text) > start:
                    pad = max(4, (y1 - y0) // 4)  # OCR boxes can be slightly tight
                    draw.rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), fill="black")
                pos += len(text) + 1
    return result, dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()
    masked, counts = mask_image(Image.open(args.input))
    masked.save(args.output)
    print(f"Masked: {counts}")  # counts only, never the values


if __name__ == "__main__":
    main()
