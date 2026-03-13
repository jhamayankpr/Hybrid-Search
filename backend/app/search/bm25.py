from rank_bm25 import BM25Okapi

class BM25Index:

    def __init__(self):
        self.docs = []
        self.bm25 = None

    def build(self, docs):

        self.docs = docs

        corpus = [d["text"].split() for d in docs]

        self.bm25 = BM25Okapi(corpus)

    def query(self, query, k=10):

        scores = self.bm25.get_scores(query.split())

        ranked = sorted(
            zip(self.docs, scores),
            key=lambda x: x[1],
            reverse=True
        )[:k]

        return [
            {"doc": d, "bm25_score": float(s)}
            for d, s in ranked
        ]