# DocuMind AI - Autonomous Document Processing Pipeline

DocuMind AI is a multi-agent system designed to process unstructured documents (PDFs, Images) securely and intelligently.

## Features
- **Autonomous Pipeline**: Ingests, extracts, cleans, redacts, classifies, and embeds documents automatically.
- **PII Redaction**: Automatically detects and redacts sensitive information (Emails, Phone numbers, Aadhaar, Credit Cards).
- **OCR Integration**: Extracts text from scanned PDFs and images using Tesseract.
- **Semantic Search**: Search through processed documents using natural language queries powered by ChromaDB and Sentence Transformers.
- **Modern Dashboard**: Sleek React/Tailwind frontend with glassmorphism aesthetics.

## Prerequisites
1. **Python 3.10+**
2. **Node.js 18+**
3. **Tesseract OCR**: 
   - Download and install from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
   - Expected path: `C:\Program Files\Tesseract-OCR\tesseract.exe` (Adjust in `backend/config.py` if different).
4. **Poppler**:
   - Required for `pdf2image`. 
   - Download for Windows and add `bin` to PATH.

## Getting Started

### 1. Start the Backend
```bash
cd backend
python run.py
```
*This will create a virtual environment, install dependencies, and start the FastAPI server.*

### 2. Start the Frontend
```bash
cd frontend
npm install
npm run dev
```

## Architecture
- **Agents**: Specialized AI workers for specific tasks.
- **Pipeline Controller**: Orchestrates the flow between agents.
- **Vector Database**: ChromaDB for storage and retrieval.
- **Frontend**: React-based dashboard for interaction.
