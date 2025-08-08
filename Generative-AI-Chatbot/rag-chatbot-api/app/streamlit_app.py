# Streamlit UI for RAG Chatbot
import streamlit as st
import requests

st.title("RAG Chatbot")

st.header("Ask a Question")
question = st.text_input("Enter your question:")
if st.button("Ask") and question:
    try:
        response = requests.post("http://localhost:8000/query/", json={"question": question})
        if response.ok:
            st.write("**Answer:**", response.json().get("answer"))
        else:
            st.error("Error: " + response.text)
    except requests.exceptions.ConnectionError:
        st.error("Backend API is not running. Please start the FastAPI server.")

st.header("Upload a File")
uploaded_file = st.file_uploader("Choose a file to upload")
if uploaded_file is not None:
    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
    try:
        response = requests.post("http://localhost:8000/upload/", files=files)
        if response.ok:
            st.success(f"Uploaded: {uploaded_file.name}")
        else:
            st.error("Upload failed: " + response.text)
    except requests.exceptions.ConnectionError:
        st.error("Backend API is not running. Please start the FastAPI server.")
