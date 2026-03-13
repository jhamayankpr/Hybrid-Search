import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class VectorIndex:

    def __init__(self):

        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.docs = []

    def build(self, docs):

        self.docs = docs

        embeddings = self.model.encode(
            [d["text"] for d in docs],
            convert_to_numpy=True
        )

        dim = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

    def query(self, query, k=10):

        q = self.model.encode([query])

        D, I = self.index.search(q, k)

        results = []

        for idx, score in zip(I[0], D[0]):

            results.append({
                "doc": self.docs[idx],
                "vector_score": float(score)
            })

        return results