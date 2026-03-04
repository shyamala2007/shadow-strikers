import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "database", "chroma")

# Ensure directories exist
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs(CHROMA_DB_DIR, exist_ok=True)

# Tesseract Config (Adjust path if necessary for Windows)
TESSERACT_CMD = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# AI Models
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CLASSIFICATION_MODEL_NAME = "facebook/bart-large-mnli"

# PII Patterns
PII_PATTERNS = {
    "Email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
    "Phone": r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b',
    "Aadhaar": r'\b\d{4}\s\d{4}\s\d{4}\b',
    "CreditCard": r'\b(?:\d{4}[-\s]?){3}\d{4}\b'
}
