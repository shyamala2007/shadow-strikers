from transformers import pipeline
from backend.config import CLASSIFICATION_MODEL_NAME

class DocumentClassificationAgent:
    def __init__(self):
        self.classifier = pipeline("zero-shot-classification", model=CLASSIFICATION_MODEL_NAME)
        self.labels = ["invoice", "resume", "contract", "legal document", "report"]

    def classify(self, text):
        """
        Classifies the document into predefined categories.
        """
        # Take the first 1000 characters for classification to save time/resources
        result = self.classifier(text[:1000], self.labels)
        return result['labels'][0]  # Return the top label
