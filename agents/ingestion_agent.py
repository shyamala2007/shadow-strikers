import os
import shutil
from backend.config import UPLOADS_DIR

class DocumentIngestionAgent:
    def __init__(self):
        self.upload_dir = UPLOADS_DIR

    async def save_file(self, file):
        """
        Saves the uploaded file to the local uploads directory.
        """
        file_path = os.path.join(self.upload_dir, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        return file_path
