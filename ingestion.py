import os
import pandas as pd
from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def load_csv(path):
    df = pd.read_csv(path)
    return df.to_string()

def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def ingest_data(data_folder="data"):
    all_chunks = []
    metadata = []

    for file in os.listdir(data_folder):
        path = os.path.join(data_folder, file)

        # if file.endswith(".pdf"):
        #     text = load_pdf(path)
        if file.endswith(".csv"):
            text = load_csv(path)
        else:
            continue

        # chunks = chunk_text(text)
        chunks = [text]   # FIX: no chunking for structured data

        for chunk in chunks:
            all_chunks.append(chunk)
            metadata.append({"source": file})

    return all_chunks, metadata
