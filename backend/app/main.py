
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="Clinical Decision Support System",
    description="An educational RAG-based clinical evidence assistant.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Clinical Decision Support System",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "CDSS",
        "version": "0.1.0"
    }
