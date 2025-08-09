from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Dict
import shutil, os, uuid
from src.ocr.ocr_tesseract import extract_fields_from_path
from src.ocr.preprocess import pdf_to_images

app = FastAPI(title="IDP Mini API")

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./data/uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

class ExtractResponse(BaseModel):
    doc_id: str
    predictions: Dict[str, str]

@app.post('/v1/extract', response_model=ExtractResponse)
async def extract(file: UploadFile = File(...)):
    # save file
    ext = os.path.splitext(file.filename)[1].lower()
    doc_id = str(uuid.uuid4())
    filename = f"{doc_id}{ext}"
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, 'wb') as out:
        shutil.copyfileobj(file.file, out)

    # if PDF, convert to images and take first page
    images = []
    if ext == '.pdf':
        try:
            images = pdf_to_images(path, UPLOAD_DIR)
            image_path = images[0]
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"PDF processing failed: {e}")
    else:
        image_path = path

    # run OCR + extraction
    try:
        preds = extract_fields_from_path(image_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR/extraction failed: {e}")

    return ExtractResponse(doc_id=doc_id, predictions=preds)

@app.get('/')
def health():
    return {"status":"ok"}