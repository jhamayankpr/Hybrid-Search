import json
import pickle
import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from .search.hybrid import HybridSearcher

def build_indexes(input_file="data/processed/docs.jsonl"):
    """Build BM25 and vector indexes."""
    # Resolve path from project root
    project_root = Path(__file__).parent.parent.parent
    input_path = project_root / input_file
    
    # 1. Load processed data
    documents = []
    with open(input_path, 'r') as f:
        for line in f:
            documents.append(json.loads(line))

    print(f"Building indexes for {len(documents)} documents...")

    # 2. Initialize Searcher (Builds both BM25 and FAISS internally)
    searcher = HybridSearcher(documents)

    # 3. Save Artifacts
    index_dir = project_root / "data/index"
    bm25_dir = index_dir / "bm25"
    vector_dir = index_dir / "vector"
    
    bm25_dir.mkdir(parents=True, exist_ok=True)
    vector_dir.mkdir(parents=True, exist_ok=True)

    with open(bm25_dir / "model.pkl", "wb") as f:
        pickle.dump(searcher.bm25, f)
    
    # Save metadata
    with open(index_dir / "metadata.json", "w") as f:
        json.dump({
            "doc_count": len(documents),
            "model": "all-MiniLM-L6-v2",
            "embedding_dim": 384,
            "timestamp": str((index_dir / "metadata.json").stat().st_mtime if (index_dir / "metadata.json").exists() else 0)
        }, f)

    print("✅ Indexes built and saved to data/index/")

if __name__ == "__main__":
    build_indexes()