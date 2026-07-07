from pypdf import PdfReader
from openai import OpenAI
from dotenv import load_dotenv
import os
import math

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ---------------- PHASE 1: Extract text ----------------
def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


# ---------------- PHASE 2: Chunking ----------------
def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100):
    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

    return chunks


# ---------------- PHASE 3: Embeddings ----------------
def get_embedding(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


# ---------------- PHASE 4: Similarity + Retrieval ----------------
def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))

    norm_vec1 = math.sqrt(sum(a * a for a in vec1))
    norm_vec2 = math.sqrt(sum(b * b for b in vec2))

    if norm_vec1 == 0 or norm_vec2 == 0:
        return 0

    return dot_product / (norm_vec1 * norm_vec2)


def retrieve_relevant_chunks(question: str, chunk_embeddings, top_k: int = 3):
    question_embedding = get_embedding(question)

    scored_chunks = []

    for item in chunk_embeddings:
        score = cosine_similarity(question_embedding, item["embedding"])
        scored_chunks.append({
            "text": item["text"],
            "score": score
        })

    scored_chunks.sort(key=lambda x: x["score"], reverse=True)
    return scored_chunks[:top_k]


# ---------------- PHASE 5: Final Answer Generation ----------------
def answer_question(question: str, chunk_embeddings):
    # Step 1: retrieve top chunks
    top_chunks = retrieve_relevant_chunks(question, chunk_embeddings, top_k=3)

    # Step 2: combine chunk text into one context block
    context = "\n\n".join([item["text"] for item in top_chunks])

    # Step 3: build prompt
    prompt = f"""
You are a helpful PDF question-answering assistant.

Answer the user's question ONLY from the provided PDF context below.
If the answer is not available in the context, say:
"The answer was not found in the uploaded PDF."

PDF Context:
{context}

User Question:
{question}
"""

    # Step 4: ask the LLM
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You answer questions from uploaded PDF content only."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# ---------------- RUN ----------------
pdf_path = "dbms.pdf"   # yaha apni pdf ka path do

# Phase 1
pdf_text = extract_text_from_pdf(pdf_path)

# Phase 2
chunks = chunk_text(pdf_text)

# Phase 3
chunk_embeddings = []
for chunk in chunks:
    embedding = get_embedding(chunk)
    chunk_embeddings.append({
        "text": chunk,
        "embedding": embedding
    })

# Phase 5 test question
question = "What is dbms?"

final_answer = answer_question(question, chunk_embeddings)

print("QUESTION:", question)
print("\nANSWER:\n")
print(final_answer)