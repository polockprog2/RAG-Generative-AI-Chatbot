# LLM querying and prompt construction

from transformers import pipeline
from app.services import embeddings, vector_store

_generator = pipeline('text-generation', model='distilgpt2')

def answer_question(question):
    try:
        # Generate embedding for the question
        question_emb = embeddings.generate_embeddings([question])[0]
        # Retrieve top relevant chunks from vector store
        results = vector_store.query_similar_embeddings(question_emb, top_k=3)
        documents = results.get('documents', [[]])
        if not documents or not documents[0]:
            return None, "No relevant context found in the vector store. Please upload documents first."
        context = "\n".join([doc for doc in documents[0]])
        # Improved prompt for more structured answers
        prompt = (
            "You are an intelligent assistant. Use the provided context to answer the user's question clearly and concisely.\n"
            "If the answer is not in the context, say 'I don't know based on the provided information.'\n\n"
            f"Context:\n{context}\n\n"
            f"Question: {question}\n"
            "Answer (in full sentences):"
        )
        output = _generator(prompt, max_length=256, num_return_sequences=1)
        answer = output[0]['generated_text'].replace(prompt, '').strip()
        return answer, None
    except Exception as e:
        return None, str(e)
