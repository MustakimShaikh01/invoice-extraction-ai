import pytesseract
from PIL import Image
import re
import os

def image_to_text(image_path):
    img = Image.open(image_path).convert('RGB')
    text = pytesseract.image_to_string(img)
    return text

def extract_fields_from_text(text):
    # Very simple rule-based regexes for demo purposes.
    fields = {}
    # invoice number: patterns like INV-1234 or Invoice No: 12345
    m = re.search(r'(INV[-\s]?\d{1,10}|Invoice\s*No[:\.]?\s*\w+)', text, re.IGNORECASE)
    if m:
        fields['invoice_number'] = m.group(0).strip()
    # date: simple date patterns
    m = re.search(r'(\b\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4}\b|\b\w{3,9}\s+\d{1,2},\s*\d{4}\b)', text)
    if m:
        fields['date'] = m.group(0).strip()
    # total/amount
    m = re.search(r'(Total\s*[:\.]?\s*\$?\s*\d{1,3}[,\d{3}]*\.?\d{0,2}|Amount\s*[:\.]?\s*\$?\s*\d+\.?\d{0,2})', text, re.IGNORECASE)
    if m:
        fields['total'] = m.group(0).split()[-1].replace('$','').strip()
    # fallback: return whole OCR text if nothing found
    if not fields:
        fields['full_text'] = text.strip()
    return fields

def extract_fields_from_path(image_path):
    if not os.path.exists(image_path):
        raise FileNotFoundError(image_path)
    text = image_to_text(image_path)
    preds = extract_fields_from_text(text)
    return preds