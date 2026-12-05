
# Project Architecture

This diagram illustrates the image masking workflow.

```mermaid
flowchart TD
    A["Synthetic Payment Form"] --> B["Tesseract OCR"]
    B --> C["Extract Text and Coordinates"]
    C --> D["Python Detection Logic"]
    D --> E["Regex Pattern Matching"]
    E --> F["Luhn Checksum Validation"]
    F --> G["Pillow Image Masking"]
    G --> H["Masked Output Image"]
```

