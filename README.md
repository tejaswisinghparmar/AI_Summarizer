# 🎓 AI Academic Copilot

A full-stack application powered by cutting-edge AI models to help students and educators with document extraction, intelligent summarization, and comprehensive essay review.

## ✨ Features

### 📄 **Text Extraction**
- Extract text from PDF and DOCX files
- Supports complex document layouts
- Instant copy-to-clipboard functionality
- Clean, formatted text output

### ✍️ **Intelligent Summarization**
- State-of-the-art BART model for summarization
- Handles documents of any length
- Shows reduction statistics
- Perfect for quick document overviews

### ⭐ **Essay Review System**
- Comprehensive feedback across 4 criteria:
  - **Clarity**: Writing clarity and coherence
  - **Originality**: Original thoughts and ideas
  - **Structure**: Organization and flow
  - **References**: Citation quality
- Score each criterion 1-10
- AI-powered, intelligent feedback
- Overall score calculation

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- 4GB RAM minimum
- 10GB disk space for AI models
- Virtual environment (already set up)

### Installation (One Command!)

```bash
# Option 1: Using the startup script (Recommended)
cd /home/BLACK/Desktop/AI_Summary
./start.sh

# Option 2: Manual startup
# Terminal 1 - Backend
cd /home/BLACK/Desktop/AI_Summary/backend
source ../.venv/bin/activate
uvicorn app.main:app --host 127.0.0.1 --port 8000

# Terminal 2 - Frontend
cd /home/BLACK/Desktop/AI_Summary
source .venv/bin/activate
python3 serve_frontend.py
```

### Access the Application

Open your browser and navigate to:
```
http://localhost:3000
```

## 📁 Project Structure

```
AI_Summary/
├── backend/                          # FastAPI backend
│   ├── app/
│   │   ├── main.py                   # Main FastAPI app
│   │   ├── api/
│   │   │   ├── routes_extract.py     # Text extraction endpoints
│   │   │   ├── routes_summarize.py   # Summarization endpoints
│   │   │   └── routes_review.py      # Essay review endpoints
│   │   ├── services/
│   │   │   ├── extractor.py          # PDF/DOCX extraction logic
│   │   │   ├── summarizer.py         # BART summarization model
│   │   │   └── reviewer.py           # T5 review model
│   │   └── core/
│   │       └── schemas.py            # Pydantic data models
│   └── requirements.txt
│
├── frontend/                         # Single-page application
│   └── index.html                    # All-in-one frontend
│
├── .venv/                           # Virtual environment
├── serve_frontend.py                # Frontend web server
├── start.sh                         # One-click startup script
├── test_backend_comprehensive.py   # API test suite
├── SETUP_GUIDE.md                  # Detailed setup guide
└── README.md                        # This file
```

## 🔧 API Endpoints

### Base URL: `http://127.0.0.1:8000`

#### Root
```
GET /
```
Welcome message endpoint.

#### Extract Text
```
POST /extract_text
```
Extract text from uploaded PDF or DOCX file.

**Request**: Multipart form data with file
```bash
curl -X POST http://127.0.0.1:8000/extract_text \
  -F "file=@document.pdf"
```

**Response**:
```json
{
  "filename": "document.pdf",
  "extracted_text": "Extracted content..."
}
```

#### Summarize Text
```
POST /summarize
```
Generate intelligent summary of provided text.

**Request**:
```bash
curl -X POST http://127.0.0.1:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Your long text here..."}'
```

**Response**:
```json
{
  "original_text_length": 1500,
  "summary": "Concise summary..."
}
```

#### Review Essay
```
POST /review
```
Get comprehensive essay feedback.

**Request**:
```bash
curl -X POST http://127.0.0.1:8000/review \
  -H "Content-Type: application/json" \
  -d '{"text": "Your essay here..."}'
```

**Response**:
```json
{
  "clarity": {
    "score": 8,
    "feedback": "Your writing is clear and concise..."
  },
  "originality": {
    "score": 7,
    "feedback": "Good original thoughts..."
  },
  "structure": {
    "score": 9,
    "feedback": "Well-organized essay..."
  },
  "references": {
    "score": 8,
    "feedback": "Good citation practices..."
  }
}
```

## 📚 Interactive API Documentation

Once running, visit:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 🧪 Testing

Run the comprehensive test suite:

```bash
cd /home/BLACK/Desktop/AI_Summary
python3 test_backend_comprehensive.py
```

Tests performed:
- ✅ Root endpoint
- ✅ Short text summarization
- ✅ Long text summarization
- ✅ Review of well-written essays
- ✅ Review of poorly-written essays
- ✅ File extraction validation

## 🎯 Technology Stack

### Backend
- **Framework**: FastAPI (high-performance, async)
- **Server**: Uvicorn (ASGI server)
- **AI Models**: Hugging Face Transformers
  - Text Extraction: PyMuPDF + python-docx
  - Summarization: facebook/bart-large-cnn
  - Review: google/t5-base
- **Language**: Python 3.10+

### Frontend
- **Architecture**: Single-Page Application (SPA)
- **Technologies**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Responsive, mobile-first
- **Server**: Python's built-in HTTP server

## ⚡ Performance

| Operation | Time | Notes |
|-----------|------|-------|
| Extract Text (PDF) | <1s | Instant processing |
| Extract Text (DOCX) | <1s | Instant processing |
| Summarize (short) | 30-60s | First run: model loading |
| Summarize (short) | 2-5s | Subsequent runs |
| Review Essay | 1-2 min | First run: model loading |
| Review Essay | 10-30s | Subsequent runs |

## 🎨 Features Overview

### User Interface
- ✨ Beautiful gradient design with purple/blue theme
- 📱 Responsive layout (desktop, tablet, mobile)
- 🎯 Intuitive navigation between services
- ⚡ Real-time character counters
- 📊 Statistics display for summarization
- 🎯 Color-coded scoring badges for reviews
- 📋 Copy-to-clipboard for all results
- 💫 Smooth animations and transitions
- 🔄 Loading indicators during processing
- 🚨 Clear error messages

### Backend Features
- 🚀 Async request handling
- 🔐 Input validation with Pydantic
- 📝 Comprehensive error handling
- 🧠 Lazy model loading (faster startup)
- ⚙️ CPU-friendly configuration
- 📡 CORS ready for development
- 🎯 RESTful API design

## 📖 Usage Examples

### Extract Text
1. Click "Extract Text" in navigation
2. Select a PDF or DOCX file
3. Click "Extract Text"
4. Copy extracted text to clipboard

### Summarize
1. Click "Summarize" in navigation
2. Paste long text
3. Click "Generate Summary"
4. View summary with statistics

### Review Essay
1. Click "Review Essay" in navigation
2. Paste your essay
3. Click "Review Essay"
4. Get scores (1-10) for each criterion
5. Read AI-generated feedback

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
lsof -i :8000
# Kill the process if needed
pkill -f uvicorn
```

### Frontend won't load
```bash
# Check if port 3000 is in use
lsof -i :3000
# Verify frontend files exist
ls frontend/index.html
```

### Models not downloading
- Check internet connection
- Requires ~3GB for models
- First run downloads from Hugging Face

### Virtual environment issues
```bash
cd /home/BLACK/Desktop/AI_Summary
source .venv/bin/activate
pip install -r backend/requirements.txt
```

## 📊 System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 2 cores | 4+ cores |
| RAM | 4GB | 8GB+ |
| Storage | 12GB | 20GB |
| Network | 1Mbps | 10Mbps+ |
| OS | Linux/macOS/Windows | Linux/macOS |

## 🔐 Privacy & Security

- 🔒 All processing happens on your machine
- 📵 No data sent to external servers (except Hugging Face for first-time model download)
- 🚫 No tracking or analytics
- 💾 No data storage or logs
- ✅ Safe for sensitive documents

## 🚀 Future Enhancements

Planned features:
- [ ] Multiple language support
- [ ] Batch document processing
- [ ] Citation format conversion
- [ ] Custom rubric creation
- [ ] Export to PDF/DOCX
- [ ] Dark mode
- [ ] Browser storage for history
- [ ] Advanced plagiarism detection
- [ ] Mobile app version
- [ ] Collaborative features

## 📝 License

Open source - MIT License

## 🙏 Credits

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [PyMuPDF](https://pymupdf.readthedocs.io/)
- [python-docx](https://python-docx.readthedocs.io/)
- [PyTorch](https://pytorch.org/)

Models:
- [facebook/bart-large-cnn](https://huggingface.co/facebook/bart-large-cnn)
- [google/t5-base](https://huggingface.co/google/t5-base)

## 💬 Support

For issues or questions:
1. Check the [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. Review API documentation at http://127.0.0.1:8000/docs
3. Check logs in `/tmp/copilot_*.log`

## 📧 Contact

Questions? Feedback? Create an issue in the repository!

---

## 🎓 Tips for Best Results

### Essay Review
- Submit complete, well-formatted essays
- Include introduction, body, and conclusion
- Use proper citation format
- Longer essays (500+ words) get better feedback

### Summarization
- Works best with technical and informative texts
- Very short texts (<100 chars) may not summarize well
- Results are better for structured content

### Text Extraction
- PDF quality affects extraction accuracy
- Scanned PDFs work but OCR is not built-in
- DOCX files extract perfectly
- Complex tables may need manual adjustment

---

**Made with ❤️ for students and educators**

**Current Version**: 1.0.0  
**Last Updated**: January 2025  
**Status**: Fully Functional ✅
