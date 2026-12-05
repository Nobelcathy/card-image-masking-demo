# Card Image Masking Demo

A Python-based document processing project that detects and masks sensitive payment card information in images using Optical Character Recognition (OCR).

This is an independent learning project built using synthetic data. It contains no employer or client code, documents, or data.

## Project Overview

Payment-related documents may contain sensitive information such as card numbers, expiry dates, and CVV values.

This project demonstrates a basic automated approach to identifying these values in images and masking them using Python.

## Architecture

The application follows this workflow:

1. Read a synthetic payment form image.
2. Extract text and word coordinates using Tesseract OCR.
3. Identify potential card numbers, expiry dates, and labelled CVV values.
4. Validate card numbers using the Luhn checksum.
5. Draw black rectangles over detected sensitive information.
6. Save the masked output image.

See [Project Architecture](docs/architecture.md).

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| Tesseract OCR | Text extraction from images |
| Pytesseract | Python integration with Tesseract |
| Pillow | Image processing and masking |
| Regular Expressions | Sensitive information detection |
| Pytest | Automated testing |

## Project Structure

```text
card-image-masking-demo/
├── docs/
│   └── architecture.md
├── samples/
│   ├── input.png
│   └── output.png
├── screenshots/
├── mask.py
├── make_sample.py
├── test_mask.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Prerequisites

- Python 3.11 or compatible version
- Tesseract OCR
- Git

### Install Tesseract on macOS

```bash
brew install tesseract
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python dependencies

```bash
pip install -r requirements.txt
```

## Run the Project

Generate the synthetic payment form:

```bash
python make_sample.py
```

Run the masking application:

```bash
python mask.py samples/input.png samples/output.png
```

The masked image is saved to `samples/output.png`.

## Sample Results

### Input Image

![Input payment form](samples/input.png)

### Masked Output

![Masked payment form](samples/output.png)

## Run Automated Tests

```bash
python -m pytest -v
```

The current test suite contains four tests covering:

- Luhn checksum validation
- Sensitive information detection
- Ignoring unrelated numbers
- End-to-end image masking

Latest local test result: 4 passed.

## Current Limitations

- OCR accuracy depends on image quality and text orientation.
- Handwritten, blurred, or rotated text may not be detected.
- OCR misclassification can cause false negatives.
- CVV detection depends on the label being recognized correctly.
- Masking accuracy depends on OCR bounding boxes.
- This implementation is not PCI DSS compliant or production-ready.

## Future Enhancements

- Improve OCR error handling and text normalization.
- Support multiple image formats.
- Add confidence-based detection.
- Improve redaction verification.
- Add structured processing logs and reports.
- Support batch image processing.

## Security Disclaimer

This repository is intended strictly for educational purposes and uses synthetic data only.

It is not a certified payment-card protection solution. Never use it to process real payment card information or production customer documents.
