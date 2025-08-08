from fastapi import APIRouter, UploadFile, File
from app.services import parser, embeddings, vector_store
from app.services.ocr import extract_text_from_image
from app.config import UPLOAD_DIR
from app.utils.helpers import chunk_text
import os
from PIL import Image

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_DIR, file.filename)
    print(f"[DEBUG] Saving uploaded file to: {file_location}")
    with open(file_location, "wb") as f:
        f.write(await file.read())
    print(f"[DEBUG] File saved. Checking file type...")
    # Check if file is an image using Pillow
    is_image = False
    try:
        with Image.open(file_location) as img:
            img.verify()
            is_image = True
    except Exception:
        is_image = False
    if is_image:
        print(f"[DEBUG] Detected image file. Running OCR...")
        text = extract_text_from_image(file_location)
    else:
        print(f"[DEBUG] Not an image. Parsing file...")
        text = parser.parse_file(file_location)
    if not text:
        print(f"[ERROR] No text extracted from file: {file.filename}")
        return {"filename": file.filename, "status": "parsed but no text extracted"}
    print(f"[DEBUG] File parsed. Chunking text...")
    chunks = chunk_text(text, chunk_size=500)
    chunks = [c for c in chunks if c.strip()]
    if not chunks:
        print(f"[ERROR] No valid chunks generated from file: {file.filename}")
        return {"filename": file.filename, "status": "no valid chunks generated"}
    try:
        print(f"[DEBUG] Generating embeddings for chunks...")
        embs = embeddings.generate_embeddings(chunks)
        ids = [f"{file.filename}_chunk_{i}" for i in range(len(chunks))]
        print(f"[DEBUG] Storing embeddings in vector store...")
        vector_store.store_embeddings(embs, ids=ids, chunk_texts=chunks)
        print(f"[DEBUG] Upload, parse, chunk, and embed complete for: {file.filename}")
        return {"filename": file.filename, "status": f"uploaded, parsed, chunked ({len(chunks)}), and embedded"}
    except Exception as e:
        print(f"[ERROR] embedding/vector store error: {e}")
        return {"filename": file.filename, "status": f"embedding/vector store error: {e}"}
