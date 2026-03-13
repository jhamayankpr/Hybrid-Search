import pytest
from app.search.bm25 import BM25Index


def test_bm25_build():
    """Test BM25 index building."""
    docs = [
        {"doc_id": "1", "text": "machine learning algorithms"},
        {"doc_id": "2", "text": "deep learning neural networks"},
        {"doc_id": "3", "text": "natural language processing"}
    ]
    
    index = BM25Index()
    index.build(docs)
    
    assert index.bm25 is not None
    assert len(index.docs) == 3


def test_bm25_query():
    """Test BM25 query returns ranked results."""
    docs = [
        {"doc_id": "1", "text": "machine learning algorithms"},
        {"doc_id": "2", "text": "deep learning neural networks"},
        {"doc_id": "3", "text": "natural language processing"}
    ]
    
    index = BM25Index()
    index.build(docs)
    
    results = index.query("machine learning", k=2)
    
    assert len(results) == 2
    assert "bm25_score" in results[0]
    assert results[0]["doc"]["doc_id"] == "1"  # Should rank doc1 highest


def test_bm25_score_ordering():
    """Test BM25 scores are in descending order."""
    docs = [
        {"doc_id": "1", "text": "python programming language"},
        {"doc_id": "2", "text": "python python python"},
        {"doc_id": "3", "text": "java programming"}
    ]
    
    index = BM25Index()
    index.build(docs)
    
    results = index.query("python", k=3)
    
    # Scores should be descending
    for i in range(len(results) - 1):
        assert results[i]["bm25_score"] >= results[i + 1]["bm25_score"]
