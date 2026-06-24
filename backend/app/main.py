from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title = "SmartDoc AI",
    description = "Upload PDFs and ask questions using AI-powered RAG",
    version = "1.0.0",
    docs_url = "/docs",
)

app.add_middleware(
    CORSMiddleware,

    allow_origins=["http://localhost:3000"],   # React default port
    allow_credentials=True,
    allow_methods=["*"],       # Allow all HTTP methods (GET, POST, DELETE, etc.)
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    """
    Root endpoint - confirms the server is running
    Visit: http://localhost:8000/
    """
    return {
        "message" : "Welcome to SmartDoc AI API",
        "status" : "running",
        "docs" : "Visit /docs for API documentation"
    }
    

@app.get("/health")
def health_check():
    """
    Health check endpoint
    Used to verify the server is alive and responding
    Visit: http://localhost:8000/health
    """

    return {
        "status" : "healthy",
        "service" : "smartDoc AI Backend",
        "version" : "1.0.0"
    }

@app.get("/api/info")
def api_info():
    """
    Returns information about the API endpoints we'll build
    Visit: http://localhost:8000/api/info
    """

    return {
        "available_endpoints": [
            {
                "path": "POST /api/upload",
                "description": "Upload a PDF document",
                "status": "coming soon"
            },
            {
                "path": "POST /api/ask",
                "description": "Ask a question about uploaded document",
                "status": "coming soon"
            },
            {
                "path": "GET /api/documents",
                "description": "List all uploaded documents",
                "status": "coming soon"
            }
        ]
    }