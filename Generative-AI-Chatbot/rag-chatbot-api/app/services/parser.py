# File parsing logic for PDF, DOCX, TXT, CSV, images
import os
import pytesseract
from PIL import Image
from langchain_community.document_loaders import PyPDFLoader, CSVLoader
import textract

def parse_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext in ['.png', '.jpg', '.jpeg', '.bmp', '.tiff']:
        # OCR for images
        text = pytesseract.image_to_string(Image.open(file_path))
        return text
    elif ext == '.txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    elif ext == '.pdf':
        loader = PyPDFLoader(file_path)
        docs = loader.load()
        return "\n".join([doc.page_content for doc in docs])
    elif ext == '.csv':
        loader = CSVLoader(file_path)
        docs = loader.load()
        return "\n".join([doc.page_content for doc in docs])
    elif ext == ".doc":
        try:
            text = textract.process(file_path).decode("utf-8")
            return text
        except Exception as e:
            print(f"[ERROR] Failed to parse .doc file: {e}")
            return ""
    return None
