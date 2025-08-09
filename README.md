# Intelligent Document Processing — macOS Starter (CPU-friendly)

A minimal end-to-end example project you can run on a MacBook (Intel or Apple Silicon).  
This demo uses **Tesseract OCR** via `pytesseract` and a small rule-based extractor (regex) to demonstrate document ingestion, OCR, and field extraction.

**Features**
- Upload image or PDF via FastAPI `/v1/extract`.
- OCR with Tesseract (or fallback to pytesseract).
- Simple invoice field extraction (invoice number, date, total) using regex.
- Sample invoice image included.

---

## Prerequisites (macOS)

1. Homebrew (https://brew.sh/) installed.
2. Install system packages:

```bash
brew install tesseract
brew install poppler   # required for pdf -> image conversion (pdf2image)
```

If you can't use Homebrew, install Tesseract and Poppler via alternate macOS methods.

## Python (recommended)

Use Python 3.10+ (pyenv or system).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Note: `easyocr` is intentionally omitted to keep CPU requirements lower. This demo uses `pytesseract`.

## Run locally

```bash
export UPLOAD_DIR=./data/uploads
mkdir -p $UPLOAD_DIR
uvicorn src.api.main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs to try the `/v1/extract` endpoint (Upload the sample image in `sample_data/sample_invoice.png`).

## Docker (optional)

A Dockerfile is included, but the container will still require the Tesseract binary. You can build and run if you install tesseract in the image or bind-mount the host tesseract binary.

---

## What’s included

- `src/api/main.py` — FastAPI app with `/v1/extract`.
- `src/ocr/ocr_tesseract.py` — OCR + simple regex extractor.
- `src/ocr/preprocess.py` — pdf -> images using pdf2image.
- `requirements.txt`
- `docker/Dockerfile.api`
- `sample_data/sample_invoice.png` — generated sample invoice image.
- `README.md`

---

If you want, I can:
- Replace the rule-based extractor with LayoutLMv3 or Donut *fine-tuning* stubs (will need GPU and more setup).
- Add PostgreSQL persistence and Docker Compose.# invoice-extraction-ai
