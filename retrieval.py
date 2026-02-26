import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

class HybridRetriever:
    def __init__(self, documents):
        self.documents = documents
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        # Dense embeddings
        embeddings = self.model.encode(documents)
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(np.array(embeddings))

        # Sparse
        tokenized = [doc.split() for doc in documents]
        self.bm25 = BM25Okapi(tokenized)

    def retrieve(self, query, k=5):
        # Dense search
        query_vec = self.model.encode([query])
        _, dense_idx = self.index.search(np.array(query_vec), k)

        # Sparse search
        tokenized_query = query.split()
        sparse_scores = self.bm25.get_scores(tokenized_query)
        sparse_idx = np.argsort(sparse_scores)[-k:]

        # Combine
        combined_idx = list(set(dense_idx[0]) | set(sparse_idx))
        return combined_idx[:k]

