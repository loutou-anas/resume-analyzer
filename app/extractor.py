import pytesseract
from pdfminer.high_level import extract_text
import os

def extract_text_from_pdf(file_path):
    try:
        return extract_text(file_path)
    except Exception as e:
        return f"❌ Error extracting PDF text: {e}"

def extract_text_from_image(image):
    try:
        return pytesseract.image_to_string(image)
    except Exception as e:
        return f"❌ Error extracting image text: {e}"
