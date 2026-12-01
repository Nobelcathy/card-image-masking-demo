# Card Image Masking Demo

A small Python tool that finds payment card details in an image and covers them
with black boxes. This is an independent learning project. It uses dummy data
only and contains no employer or client code, documents or data.

## How it works
1. Tesseract OCR reads the words and their positions.
2. Patterns find card numbers, expiry dates (MM/YY) and labelled CVV values.
3. The Luhn checksum filters out most other long numbers.
4. Matching words are blacked out. Only counts are printed, never the values.

## Run it
Install [Tesseract OCR](https://github.com/tesseract-ocr/tesseract), then:

```bash
pip install -r requirements.txt
python make_sample.py
python mask.py samples/input.png samples/output.png
python -m pytest
```

## Sample
| Input | Output |
|---|---|
| ![input](samples/input.png) | ![output](samples/output.png) |

## Limitations
- Tested on a clean, generated image. Blurry, rotated or handwritten text may be missed.
- A value is detected only if it sits on one line; a CVV needs its label beside it.
- Any MM/YY value is treated as an expiry date.
- Not a PCI DSS compliant or production-ready product. Never use real card data.
