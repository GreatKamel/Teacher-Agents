import os
from dotenv import load_dotenv
from supabase import create_client, Client
import pdfplumber
from sentence_transformers import SentenceTransformer

load_dotenv()

url = os.getenv("SUPABASE_VEC_URL")
key = os.getenv("SUPABASE_VEC_KEY")

supabase = create_client(url, key)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def extract_text(pdf_path):

    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def chunk_text(text, chunk_size=500, overlap=100):

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def embed_text(text):

    embedding = embedding_model.encode(text).tolist()

    return embedding


def store_chunks(chunks, template_id):

    rows = []

    for chunk in chunks:

        embedding = embed_text(chunk)

        rows.append({
            "template_id": template_id,
            "chunk_text": chunk,
            "embedding": embedding
        })

    supabase.table("slide_chunks").insert(rows).execute()

#Main func for storing
def ingest_document(pdf_path, template_id):

    text = extract_text(pdf_path)

    chunks = chunk_text(text)

    store_chunks(chunks, template_id)

    print("Document indexed.")

def retrieve_chunks(query, template_id):

    embedding = embed_text(query)

    response = supabase.rpc(
        "match_slide_chunks",
        {
            "query_embedding": embedding,
            "match_template": template_id,
            "match_count": 5
        }
    ).execute()

    return response.data

def build_context(chunks):

    context = "\n\n".join([c["chunk_text"] for c in chunks])

    return context


#Main func for retrieval
def get_slide_context(query, template_id):

    chunks = retrieve_chunks(query, template_id)
    context = build_context(chunks)

    return context

if __name__ == '__main__':

    ingest_document('MA-7 Terme.pdf', 1)