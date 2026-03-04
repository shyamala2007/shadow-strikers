from agents.ocr_agent import OCRAgent
from agents.cleaning_agent import TextCleaningAgent
from agents.pii_agent import PIIRedactionAgent
from agents.classification_agent import DocumentClassificationAgent
from agents.embedding_agent import EmbeddingAgent
from database.vector_store import VectorStore
import datetime

class PipelineController:
    def __init__(self):
        self.ocr_agent = OCRAgent()
        self.cleaning_agent = TextCleaningAgent()
        self.pii_agent = PIIRedactionAgent()
        self.classification_agent = DocumentClassificationAgent()
        self.embedding_agent = EmbeddingAgent()
        self.vector_store = VectorStore()

    async def run_pipeline(self, file_path, original_filename):
        """
        Executes the full document processing pipeline.
        """
        # Step 1: OCR Extraction
        raw_text = self.ocr_agent.extract_text(file_path)
        
        # Step 2: Text Cleaning
        clean_text = self.cleaning_agent.clean(raw_text)
        
        # Step 3: PII Redaction
        redacted_text = self.pii_agent.redact(clean_text)
        
        # Step 4: Document Classification
        doc_type = self.classification_agent.classify(clean_text)
        
        # Step 5: Generate Embeddings
        embeddings = self.embedding_agent.generate_embeddings(clean_text)
        
        # Step 6: Store in Vector Database
        metadata = {
            "document_name": original_filename,
            "document_type": doc_type,
            "upload_time": datetime.datetime.now().isoformat(),
            "status": "processed"
        }
        
        doc_id = self.vector_store.add_document(
            text=redacted_text,
            embedding=embeddings,
            metadata=metadata
        )
        
        return {
            "id": doc_id,
            "document_name": original_filename,
            "document_type": doc_type,
            "redacted_text": redacted_text,
            "metadata": metadata
        }
