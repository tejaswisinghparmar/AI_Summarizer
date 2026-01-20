# backend/app/api/routes_extract.py

from fastapi import APIRouter, UploadFile, File, HTTPException
# 1. Import our new service function
from ..services.extractor import extract_text_from_file_content

router = APIRouter()

@router.post("/extract_text", tags=["Extraction"])
async def extract_text_from_file(file: UploadFile = File(...)):
    """
    Accepts a file (PDF/Docx), extracts the text, and returns it.
    """
    if not file:
        raise HTTPException(status_code=400, detail="No file was uploaded.")

    try:
        # 2. Read the file content as bytes
        file_content = await file.read()

        # 3. Call the service function with the file's name and content
        extracted_text = extract_text_from_file_content(
            filename=file.filename, 
            file_content=file_content
        )

        # 4. Return the result in the JSON response
        return {
            "filename": file.filename,
            "extracted_text": extracted_text
        }
    except Exception as e:
        # It's good practice to catch potential errors
        raise HTTPException(status_code=500, detail=f"An error occurred: {e}")