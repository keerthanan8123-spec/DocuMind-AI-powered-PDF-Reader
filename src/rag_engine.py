import os
from dotenv import load_dotenv
from google import genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()


def split_into_chunks(pages, chunk_size=500, overlap=100):
    chunks = []

    for page in pages:
        words = page["text"].split()
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk_text = " ".join(words[start:end])

            if chunk_text.strip():
                chunks.append({
                    "page": page["page"],
                    "text": chunk_text
                })

            start += chunk_size - overlap

    return chunks


def search_relevant_chunks(query, chunks, top_k=3):
    if not chunks:
        return []

    documents = [chunk["text"] for chunk in chunks] + [query]

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        vectors[-1], vectors[:-1]
    ).flatten()

    top_indices = similarities.argsort()[::-1][:top_k]

    results = []

    for index in top_indices:
        if similarities[index] > 0:
            results.append({
                "page": chunks[index]["page"],
                "text": chunks[index]["text"],
                "score": float(similarities[index])
            })

    return results


def generate_answer(query, relevant_chunks):
    if not relevant_chunks:
        return "I couldn't find relevant information in the uploaded PDF."

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found!")

    client = genai.Client(api_key=api_key)

    context = "\n\n".join(
        chunk["text"] for chunk in relevant_chunks
    )

    prompt = f"""
    Answer the question using only the document context.
    If the answer is unavailable, say so.

    Context:
    {context}

    Question:
    {query}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def generate_summary(text):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found!")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are DocuMind AI.

    Summarize the following document in simple English.

    Include:
    1. Main topic
    2. Important points
    3. Key concepts
    4. Conclusion

    Document:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text