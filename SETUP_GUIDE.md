# 🎓 AI Academic Copilot - Complete Setup & Usage Guide

## Overview

AI Academic Copilot is a full-stack application with:
- **Backend**: FastAPI server providing AI-powered services
- **Frontend**: Modern single-page web application with intuitive UI
- **Services**: 
  - 📄 **Text Extraction**: Extract text from PDF/DOCX files
  - ✍️ **Text Summarization**: Generate intelligent summaries using BART
  - ⭐ **Essay Review**: Comprehensive feedback using T5 model

---

## Project Structure

```
AI_Summary/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── api/
│   │   │   ├── routes_extract.py
│   │   │   ├── routes_summarize.py
│   │   │   └── routes_review.py
│   │   ├── services/
│   │   │   ├── extractor.py
│   │   │   ├── summarizer.py
│   │   │   └── reviewer.py
│   │   └── core/
│   │       └── schemas.py
│   └── requirements.txt
├── frontend/
│   └── index.html               # Single-page application
├── .venv/                       # Python virtual environment
├── serve_frontend.py            # Frontend server script
└── test_backend_comprehensive.py # API testing script
```

---

## Prerequisites

- Python 3.10+
- Virtual environment (already created at `.venv`)
- 4GB+ RAM (for running AI models)
- ~10GB disk space (for model weights)

---

## Installation & Setup

### Step 1: Activate Virtual Environment

```bash
cd /home/BLACK/Desktop/AI_Summary
source .venv/bin/activate
```

You should see `(.venv)` in your terminal prompt.

### Step 2: Dependencies Already Installed

All required packages are already installed:
- fastapi
- uvicorn
- python-docx
- PyMuPDF
- transformers
- torch

### Step 3: Start the Backend Server

In a terminal window (with .venv activated):

```bash
cd backend
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### Step 4: Start the Frontend Server

In a NEW terminal window (keep backend running):

```bash
cd /home/BLACK/Desktop/AI_Summary
python3 serve_frontend.py
```

You should see:
```
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║   🎓 AI ACADEMIC COPILOT FRONTEND SERVER                      ║
║                                                                ║
║   Frontend running at: http://localhost:3000                   ║
```

### Step 5: Open in Browser

Open your browser and go to:
```
http://localhost:3000
```

---

## Features & How to Use

### 1. 📄 Extract Text
- **Purpose**: Extract text from PDF or DOCX documents
- **How to use**:
  1. Click "Extract Text" in navigation
  2. Upload a PDF or DOCX file
  3. Click "Extract Text" button
  4. Results appear below with copy-to-clipboard option

### 2. ✍️ Summarize Text
- **Purpose**: Generate concise summaries of long texts
- **How to use**:
  1. Click "Summarize" in navigation
  2. Paste or type text (up to 10,000 characters)
  3. Click "Generate Summary" button
  4. View summary with statistics (original length, summary length, reduction %)
  5. Copy to clipboard if needed

### 3. ⭐ Review Essay
- **Purpose**: Get AI-powered feedback on essays
- **Criteria Evaluated**:
  - **Clarity**: Is the writing clear and understandable?
  - **Originality**: Does the essay contain original thoughts?
  - **Structure**: Is the essay well-organized?
  - **References**: Are sources properly cited?
- **How to use**:
  1. Click "Review Essay" in navigation
  2. Paste your essay (up to 10,000 characters)
  3. Click "Review Essay" button
  4. Get detailed feedback for each criterion with scores (1-10)

---

## API Endpoints

### Base URL: `http://127.0.0.1:8000`

#### 1. Root Endpoint
```
GET /
```
Returns welcome message.

#### 2. Extract Text
```
POST /extract_text
```
**Request**: Form data with file (PDF/DOCX)
**Response**: 
```json
{
  "filename": "document.pdf",
  "extracted_text": "..."
}
```

#### 3. Summarize
```
POST /summarize
```
**Request**:
```json
{
  "text": "Your text here..."
}
```
**Response**:
```json
{
  "original_text_length": 500,
  "summary": "Concise summary..."
}
```

#### 4. Review Essay
```
POST /review
```
**Request**:
```json
{
  "text": "Your essay here..."
}
```
**Response**:
```json
{
  "clarity": {
    "score": 8,
    "feedback": "Your writing is clear..."
  },
  "originality": {
    "score": 7,
    "feedback": "..."
  },
  "structure": {
    "score": 9,
    "feedback": "..."
  },
  "references": {
    "score": 8,
    "feedback": "..."
  }
}
```

---

## Interactive API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## Testing the API

Run the comprehensive test suite:

```bash
python3 test_backend_comprehensive.py
```

This tests:
- ✅ Root endpoint
- ✅ Short text summarization
- ✅ Long text summarization
- ✅ Review of well-written essays
- ✅ Review of poorly-written essays
- ✅ Text extraction endpoint validation

---

## Performance Notes

### First Run
- **Summarization**: May take 30-60 seconds on first use (model loading)
- **Review**: May take 1-2 minutes on first use (model loading)
- **Subsequent runs**: Much faster (models cached in memory)

### Model Information
- **Summarization**: facebook/bart-large-cnn (~1.6GB)
- **Review**: google/t5-base (~1GB)
- Both run on CPU for compatibility

---

## Troubleshooting

### Issue: "Address already in use"
```bash
# Kill existing process
pkill -f uvicorn
# Or use different port
uvicorn app.main:app --port 8001
```

### Issue: "ModuleNotFoundError"
```bash
# Make sure virtual environment is activated
source .venv/bin/activate
```

### Issue: Models not downloading
- Check internet connection
- Models download from Hugging Face on first use
- Requires ~3GB free disk space

### Issue: Port 3000 already in use
```bash
# Use different port
python3 -c "
import http.server, socketserver
PORT = 5000
Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(('', PORT), Handler) as httpd:
    print(f'Server at http://localhost:{PORT}')
    httpd.serve_forever()
"
```

---

## System Requirements

| Component | Requirement |
|-----------|------------|
| CPU | Any modern processor |
| RAM | 4GB minimum, 8GB recommended |
| Disk | 10GB for models + 2GB for application |
| Network | For downloading AI models |
| Browser | Chrome, Firefox, Safari, Edge (modern versions) |

---

## Features Overview

### Backend Architecture
- **Framework**: FastAPI (async, high-performance)
- **Server**: Uvicorn (production-ready ASGI server)
- **Models**: Hugging Face transformers library
- **Lazy Loading**: Models load only when needed (faster startup)

### Frontend Features
- **Single-Page Application (SPA)**: No page reloads
- **Responsive Design**: Works on mobile, tablet, desktop
- **Real-time Feedback**: Character counts, loading indicators
- **Copy-to-Clipboard**: Easy sharing of results
- **Error Handling**: User-friendly error messages
- **No Build Required**: Pure HTML/CSS/JavaScript

---

## Best Practices

### For Summarization
1. Use texts longer than 100 characters for best results
2. Technical documents summarize better than narrative
3. Very long texts (>5000 chars) take longer to process

### For Essay Review
1. Submit complete essays (not fragments)
2. Review works best with 300+ word essays
3. Provide full context (introduction, body, conclusion)
4. Include citations/references for accurate scoring

### For Text Extraction
1. PDF quality affects extraction accuracy
2. Scanned PDFs work but OCR is not built-in
3. DOCX files extract with perfect accuracy
4. Complex layouts may need manual adjustment

---

## Future Enhancements

Potential features:
- [ ] Multiple language support
- [ ] Batch processing
- [ ] Document comparison
- [ ] Citation formatting
- [ ] Custom rubrics
- [ ] Export to PDF/DOCX
- [ ] User accounts and history
- [ ] Advanced plagiarism detection

---

## Support & Documentation

- **Swagger API Docs**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **GitHub**: [Your repo here]
- **Issues**: Create an issue for bugs

---

## License

This project uses open-source AI models from Hugging Face.

---

## Credits

Built with ❤️ using:
- FastAPI
- Hugging Face Transformers
- PyMuPDF & python-docx
- PyTorch

---

**Happy Academic Writing! 🎓✨**
