from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from agents.ingestion_agent import DocumentIngestionAgent
from pipeline.pipeline_controller import PipelineController
from database.vector_store import VectorStore
from agents.embedding_agent import EmbeddingAgent
import os

app = FastAPI(title="DocuMind AI API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ingestion_agent = DocumentIngestionAgent()
pipeline_controller = PipelineController()
vector_store = VectorStore()
embedding_agent = EmbeddingAgent()

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        # Save file
        file_path = await ingestion_agent.save_file(file)
        
        # Run pipeline
        result = await pipeline_controller.run_pipeline(file_path, file.filename)
        
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def list_documents():
    try:
        docs = vector_store.list_all_documents()
        return {"status": "success", "data": docs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/search")
async def search_documents(query: str):
    try:
        # Generate embedding for the query
        query_embedding = embedding_agent.generate_embeddings(query)
        
        # Search in vector store
        results = vector_store.search(query_embedding)
        
        return {"status": "success", "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
