import re

class TextCleaningAgent:
    def clean(self, text):
        """
        Cleans and normalizes the extracted text.
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove non-ASCII characters
        text = text.encode("ascii", "ignore").decode()
        
        # Normalize text (strip leading/trailing whitespace)
        text = text.strip()
        
        return text
