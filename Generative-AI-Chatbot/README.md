# Generative-AI-Chatbot
# RAG Chatbot API

A Generative AI chatbot with Retrieval-Augmented Generation (RAG) using FastAPI.

## Project Structure

## Key Libraries
- FastAPI (API framework)
- pytesseract (OCR for images)
- Pillow (image processing and image type detection)
- langchain-community (document parsing)
- Other LLM, Embedding, and Vector DB libraries as needed

```
rag-chatbot-api/
│
├── app/
│   ├── main.py
│   ├── routers/
│   │   ├── upload.py
│   │   └── query.py
│   ├── services/
│   │   ├── parser.py
│   │   ├── ocr.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── llm.py
│   ├── utils/
│   │   └── helpers.py
│   └── config.py
├── data/
│   ├── uploads/
│   └── vector_store/
├── requirements.txt
├── .env
├── README.md
└── sample_files/
```

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Set your environment variables in `.env`.
   '''
   Put the openai api key in '.env'
   
   '''
4. Run the API:
   ```
   uvicorn app.main:app --reload
   streamlit run app/streamlit_app.py
   ```


## Endpoints
- `POST /upload/` — Upload a file (PDF, DOCX, TXT, CSV, or image)
   - If an image is uploaded, text is extracted using OCR (pytesseract).
   - For other file types, text is parsed using the appropriate parser.
- `POST /query/` — Ask a question



