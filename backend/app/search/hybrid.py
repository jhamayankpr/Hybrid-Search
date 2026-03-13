from typing import List, Dict, Any
from .bm25 import BM25Index
from .vector import VectorIndex


def normalize(scores: List[float]) -> List[float]:
    """Min-max normalization with divide-by-zero protection."""
    if not scores:
        return []
    
    mn = min(scores)
    mx = max(scores)

    if mx == mn:
        return [0.0 for _ in scores]

    return [(s - mn) / (mx - mn) for s in scores]


def combine(bm25_res: List[Dict], vec_res: List[Dict], alpha: float = 0.5) -> List[Dict]:
    """Combine BM25 and vector results with alpha weighting."""
    if not bm25_res or not vec_res:
        return []

    bm = [r["bm25_score"] for r in bm25_res]
    vc = [r["vector_score"] for r in vec_res]

    bm_n = normalize(bm)
    vc_n = normalize(vc)

    results = []

    for i in range(len(bm25_res)):
        hybrid = alpha * bm_n[i] + (1 - alpha) * vc_n[i]

        results.append({
            "doc": bm25_res[i]["doc"],
            "bm25_score": float(bm[i]),
            "vector_score": float(vc[i]),
            "hybrid_score": float(hybrid),
            "bm25_norm": float(bm_n[i]),
            "vector_norm": float(vc_n[i])
        })

    results.sort(key=lambda x: x["hybrid_score"], reverse=True)

    return results


class HybridSearcher:
    """Unified hybrid search interface."""
    
    def __init__(self, documents: List[Dict[str, Any]]):
        self.documents = documents
        self.bm25 = BM25Index()
        self.vector = VectorIndex()
        
        # Build indexes
        self.bm25.build(documents)
        self.vector.build(documents)
    
    def search(self, query: str, top_k: int = 10, alpha: float = 0.5) -> List[Dict]:
        """Execute hybrid search."""
        bm25_results = self.bm25.query(query, top_k)
        vector_results = self.vector.query(query, top_k)
        
        combined = combine(bm25_results, vector_results, alpha)
        return combined[:top_k]