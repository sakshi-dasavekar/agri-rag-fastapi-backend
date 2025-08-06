# Agri RAG FastAPI Proxy

This FastAPI backend acts as a proxy to the Streamlit RAG API, handling CORS and forwarding requests to get agricultural knowledge base responses.

## Features

- ✅ CORS-enabled API endpoints
- ✅ Error handling and timeout management
- ✅ Health check endpoint
- ✅ Automatic JSON parsing
- ✅ Proxy to Streamlit RAG API

## Local Development

### 1. Install dependencies:
```bash
pip install -r requirements.txt
```

### 2. Run the server:
```bash
uvicorn agri_rag_proxy:app --reload --host 0.0.0.0 --port 8000
```

### 3. Test the API:
- **Health check:** http://127.0.0.1:8000/
- **Ask endpoint:** http://127.0.0.1:8000/ask?input=How%20to%20control%20ranikhet%20disease%20in%20poultry
- **API docs:** http://127.0.0.1:8000/docs

## Deployment

### Render.com (Recommended - Free)

1. **Create account** on [render.com](https://render.com)
2. **Connect GitHub** and select this repository
3. **Configure service:**
   - **Name:** `agri-rag-api`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn agri_rag_proxy:app --host 0.0.0.0 --port $PORT`
4. **Deploy** and get your URL (e.g., `https://agri-rag-api.onrender.com`)

### Railway.app (Alternative)

1. **Create account** on [railway.app](https://railway.app)
2. **Connect GitHub** repository
3. **Deploy** automatically
4. **Get your URL** from the dashboard

### Hugging Face Spaces

1. **Create Space** on [huggingface.co](https://huggingface.co)
2. **Select FastAPI** as the SDK
3. **Upload files** and deploy

## API Endpoints

### `GET /`
Health check and API information.

**Response:**
```json
{
  "status": "ok",
  "message": "Agri RAG API Proxy is running",
  "endpoints": {
    "health": "/",
    "ask": "/ask?input=<your_question>"
  }
}
```

### `GET /ask?input=<question>`
Forward question to Streamlit RAG API and return response.

**Parameters:**
- `input` (required): Your agricultural question

**Response:**
```json
{
  "reply": "Answer from RAG system...",
  "status": "success",
  "query": "Your question",
  "datasets_used": ["Bio-Pesticides", "Disease Management"],
  "total_datasets_available": 13,
  "total_vectors": 1500
}
```

### `GET /health`
Simple health check.

**Response:**
```json
{
  "status": "healthy",
  "service": "Agri RAG API Proxy"
}
```

## Frontend Integration

Update your frontend's `script.js` to call this FastAPI backend:

```javascript
const apiUrl = "https://your-fastapi-domain/ask?input=" + encodeURIComponent(question);
```

## Error Handling

The API handles various error scenarios:
- Missing input parameter
- Streamlit API timeouts
- Network errors
- Invalid responses

All errors return a consistent JSON format with error details.

## Environment Variables

No environment variables required for basic functionality.

## Troubleshooting

### Common Issues:

1. **CORS errors:** Make sure your frontend domain is in `allow_origins`
2. **Timeout errors:** Streamlit API might be slow, increase timeout in code
3. **Deployment issues:** Check build logs on your deployment platform

### Testing:

```bash
# Test health endpoint
curl https://your-api-domain/

# Test ask endpoint
curl "https://your-api-domain/ask?input=How%20to%20grow%20tomatoes"
```