from sentence_transformers import SentenceTransformer
from backend.config import EMBEDDING_MODEL_NAME

class EmbeddingAgent:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    def generate_embeddings(self, text):
        """
        Generates vector embeddings for the given text.
        """
        embeddings = self.model.encode(text)
        return embeddings.tolist()
