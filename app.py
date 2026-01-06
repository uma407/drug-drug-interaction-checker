"""
FastAPI application for Drug-Drug Interaction Checker
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv
from src.interaction_checker import DrugInteractionChecker

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Drug-Drug Interaction Checker API",
    description="API for checking drug interactions using graph analysis and RAG",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize checker (with error handling)
openai_key = os.getenv('OPENAI_API_KEY')
use_openai = openai_key is not None and openai_key.strip() != ""

try:
    checker = DrugInteractionChecker(openai_api_key=openai_key, use_openai=use_openai)
    print(f"✓ Drug Interaction Checker initialized successfully")
    print(f"  - OpenAI RAG: {'Enabled' if use_openai else 'Disabled (using fallback)'}")
except Exception as e:
    print(f"Error initializing checker: {e}")
    print("Attempting to initialize without OpenAI...")
    checker = DrugInteractionChecker(openai_api_key=None, use_openai=False)


class MedicationRequest(BaseModel):
    medications: List[str]
    include_indirect: bool = False


class DrugInfoRequest(BaseModel):
    drug_name: str


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Drug-Drug Interaction Checker API",
        "version": "1.0.0",
        "endpoints": {
            "/check-interactions": "POST - Check medications for interactions",
            "/drug-info": "POST - Get information about a specific drug",
            "/stats": "GET - Get graph statistics",
            "/health": "GET - Health check"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy", 
        "rag_enabled": use_openai,
        "message": "API key is optional - system works without it!",
        "disclaimer": "This system is for educational purposes only. Always consult healthcare professionals for medical advice."
    }


@app.post("/check-interactions")
async def check_interactions(request: MedicationRequest):
    """
    Check a list of medications for interactions
    
    Args:
        request: MedicationRequest with list of medications
    
    Returns:
        Dictionary with flagged interactions and explanations
    """
    try:
        if not request.medications:
            raise HTTPException(status_code=400, detail="No medications provided")
        
        result = checker.check_medications(
            request.medications,
            include_indirect=request.include_indirect
        )
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/drug-info")
async def get_drug_info(request: DrugInfoRequest):
    """
    Get information about a specific drug and its interactions
    
    Args:
        request: DrugInfoRequest with drug name
    
    Returns:
        Dictionary with drug information and interactions
    """
    try:
        if not request.drug_name:
            raise HTTPException(status_code=400, detail="No drug name provided")
        
        result = checker.get_drug_info(request.drug_name)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats")
async def get_stats():
    """Get statistics about the interaction graph"""
    try:
        stats = checker.get_graph_statistics()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
