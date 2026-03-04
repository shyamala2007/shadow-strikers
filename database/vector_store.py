import chromadb
from chromadb.config import Settings
from backend.config import CHROMA_DB_DIR
import uuid

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        self.collection = self.client.get_or_create_collection(name="documind_docs")

    def add_document(self, text, embedding, metadata):
        """
        Adds a document text and its embedding to ChromaDB.
        """
        doc_id = str(uuid.uuid4())
        self.collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            metadatas=[metadata],
            documents=[text]
        )
        return doc_id

    def search(self, query_embedding, n_results=5):
        """
        Performs semantic search using query embeddings.
        """
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results

    def list_all_documents(self):
        """
        Returns all documents stored in the collection.
        """
        return self.collection.get()
