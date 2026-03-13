"""Tests for BM25 search functionality."""
import pytest
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from backend.app.search.bm25 import BM25Index


@pytest.fixture
def sample_docs():
    """Sample documents for testing."""
    return [
        {
            "doc_id": "doc1",
            "title": "Python Programming",
            "text": "Python is a high-level programming language.",
            "source": "test",
            "created_at": "2024-01-01"
        },
        {
            "doc_id": "doc2",
            "title": "Java Programming",
            "text": "Java is an object-oriented programming language.",
            "source": "test",
            "created_at": "2024-01-01"
        },
        {
            "doc_id": "doc3",
            "title": "Web Development",
            "text": "Web development involves HTML, CSS, and JavaScript.",
            "source": "test",
            "created_at": "2024-01-01"
        }
    ]


def test_bm25_init():
    """Test BM25Index initialization."""
    index = BM25Index()
    assert index.docs == []
    assert index.bm25 is None


def test_bm25_build(sample_docs):
    """Test building BM25 index."""
    index = BM25Index()
    index.build(sample_docs)
    
    assert len(index.docs) == 3
    assert index.bm25 is not None


def test_bm25_query(sample_docs):
    """Test BM25 query."""
    index = BM25Index()
    index.build(sample_docs)
    
    results = index.query("Python programming", k=2)
    
    assert len(results) <= 2
    assert all("doc" in r for r in results)
    assert all("bm25_score" in r for r in results)
    assert all(r["bm25_score"] >= 0 for r in results)


def test_bm25_query_ranking(sample_docs):
    """Test that BM25 ranks relevant documents higher."""
    index = BM25Index()
    index.build(sample_docs)
    
    results = index.query("Python", k=3)
    
    # Python doc should be ranked first
    assert results[0]["doc"]["doc_id"] == "doc1"
    assert results[0]["bm25_score"] > results[1]["bm25_score"]


def test_bm25_query_no_results(sample_docs):
    """Test query with no matching documents."""
    index = BM25Index()
    index.build(sample_docs)
    
    results = index.query("xyz123notfound", k=10)
    
    # Should still return results but with low scores
    assert len(results) > 0


def test_bm25_query_top_k(sample_docs):
    """Test that top_k parameter is respected."""
    index = BM25Index()
    index.build(sample_docs)
    
    results_k1 = index.query("programming", k=1)
    results_k2 = index.query("programming", k=2)
    results_k10 = index.query("programming", k=10)
    
    assert len(results_k1) == 1
    assert len(results_k2) == 2
    assert len(results_k10) == 3  # Only 3 docs total


def test_bm25_scores_sorted(sample_docs):
    """Test that results are sorted by score."""
    index = BM25Index()
    index.build(sample_docs)
    
    results = index.query("programming", k=10)
    
    scores = [r["bm25_score"] for r in results]
    assert scores == sorted(scores, reverse=True)
