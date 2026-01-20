# backend/app/services/extractor.py

import docx
import fitz  # PyMuPDF
from fastapi import UploadFile

def extract_text_from_file_content(filename: str, file_content: bytes) -> str:
    """
    Extracts text from a file's content based on its extension.
    """
    text = ""
    try:
        if filename.endswith(".docx"):
            # The python-docx library needs a file-like object, so we wrap the bytes in io.BytesIO
            import io
            doc = docx.Document(io.BytesIO(file_content))
            for para in doc.paragraphs:
                text += para.text + "\n"

        elif filename.endswith(".pdf"):
            # PyMuPDF (fitz) can open a PDF from bytes directly
            with fitz.open(stream=file_content, filetype="pdf") as doc:
                for page in doc:
                    text += page.get_text() + "\n"
        
        else:
            return "Unsupported file type. Please upload a .docx or .pdf file."

    except Exception as e:
        return f"An error occurred while processing the file: {e}"

    return text