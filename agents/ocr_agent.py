import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
from backend.config import TESSERACT_CMD

# Configure tesseract path for Windows
if os.path.exists(TESSERACT_CMD):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

class OCRAgent:
    def __init__(self):
        pass

    def extract_text(self, file_path):
        """
        Extracts text from PDF or Image files.
        """
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            return self._process_pdf(file_path)
        elif ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
            return self._process_image(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")

    def _process_pdf(self, pdf_path):
        pages = convert_from_path(pdf_path)
        full_text = ""
        for i, page in enumerate(pages):
            text = pytesseract.image_to_string(page)
            full_text += f"\n--- Page {i+1} ---\n{text}"
        return full_text

    def _process_image(self, image_path):
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
