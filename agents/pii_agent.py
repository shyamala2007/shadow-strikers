import re
from backend.config import PII_PATTERNS

class PIIRedactionAgent:
    def __init__(self):
        self.patterns = PII_PATTERNS

    def redact(self, text):
        """
        Detects and redacts PII using regex patterns.
        """
        redacted_text = text
        for label, pattern in self.patterns.items():
            redacted_text = re.sub(pattern, f"[REDACTED {label.upper()}]", redacted_text)
        
        return redacted_text
