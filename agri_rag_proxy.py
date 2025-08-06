from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import requests
import json

app = FastAPI(title="Agri RAG API Proxy", version="1.0.0")

# Allow all origins (for dev; restrict in prod)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend domain in production!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STREAMLIT_API_URL = "https://agri-rag-system-ry65qtqwszaamageffreuw.streamlit.app/?input="

@app.get("/")
def root():
    return {
        "status": "ok", 
        "message": "Agri RAG API Proxy is running",
        "endpoints": {
            "health": "/",
            "ask": "/ask?input=<your_question>"
        }
    }

@app.get("/ask")
def ask(input: str = Query(..., description="Your agricultural question")):
    """
    Forward the question to the Streamlit RAG API and return the response.
    """
    if not input or not input.strip():
        return {
            "status": "error",
            "error": "Missing or empty input parameter",
            "reply": None,
            "query": input
        }
    
    try:
        # Forward the question to the Streamlit RAG API
        streamlit_url = STREAMLIT_API_URL + requests.utils.quote(input.strip())
        response = requests.get(streamlit_url, timeout=30)
        
        if response.status_code == 200:
            # Try to parse JSON response
            try:
                data = response.json()
                return data
            except json.JSONDecodeError:
                # If not JSON, return as text
                return {
                    "status": "success",
                    "reply": response.text,
                    "query": input,
                    "note": "Response was not in JSON format"
                }
        else:
            return {
                "status": "error",
                "error": f"Streamlit API returned status {response.status_code}",
                "reply": None,
                "query": input
            }
            
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "error": "Request to Streamlit API timed out",
            "reply": None,
            "query": input
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error": f"Request failed: {str(e)}",
            "reply": None,
            "query": input
        }
    except Exception as e:
        return {
            "status": "error",
            "error": f"Unexpected error: {str(e)}",
            "reply": None,
            "query": input
        }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Agri RAG API Proxy"}