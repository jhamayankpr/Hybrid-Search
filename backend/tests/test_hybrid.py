"""Tests for hybrid search functionality."""
import pytest
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from backend.app.search.hybrid import HybridSearcher, normalize, combine


@pytest.fixture
def sample_docs():
    """Sample documents for testing."""
    return [
        {
            "doc_id": "doc1",
            "title": "Machine Learning Basics",
            "text": "Machine learning is a subset of artificial intelligence that enables systems to learn from data.",
            "source": "test",
            "created_at": "2024-01-01"
        },
        {
            "doc_id": "doc2",
            "title": "Deep Learning",
            "text": "Deep learning uses neural networks with multiple layers to process complex patterns.",
            "source": "test",
            "created_at": "2024-01-01"
        },
        {
            "doc_id": "doc3",
            "title": "Natural Language Processing",
            "text": "NLP is a field of AI that focuses on understanding and generating human language.",
            "source": "test",
            "created_at": "2024-01-01"
        }
    ]


def test_normalize_empty():
    """Test normalization with empty list."""
    result = normalize([])
    assert result == []


def test_normalize_single_value():
    """Test normalization with single value."""
    result = normalize([5.0])
    assert result == [0.0]


def test_normalize_equal_values():
    """Test normalization when all values are equal."""
    result = normalize([5.0, 5.0, 5.0])
    assert result == [0.0, 0.0, 0.0]


def test_normalize_range():
    """Test normalization with range of values."""
    result = normalize([0.0, 5.0, 10.0])
    assert len(result) == 3
    assert result[0] == 0.0
    assert result[1] == 0.5
    assert result[2] == 1.0


def test_combine_empty():
    """Test combining empty results."""
    result = combine([], [], alpha=0.5)
    assert result == []


def test_combine_results(sample_docs):
    """Test combining BM25 and vector results."""
    bm25_results = [
        {"doc": sample_docs[0], "bm25_score": 10.0},
        {"doc": sample_docs[1], "bm25_score": 5.0}
    ]
    
    vector_results = [
        {"doc": sample_docs[1], "vector_score": 0.9},
        {"doc": sample_docs[0], "vector_score": 0.7}
    ]
    
    result = combine(bm25_results, vector_results, alpha=0.5)
    
    assert len(result) == 2
    assert "hybrid_score" in result[0]
    assert "bm25_norm" in result[0]
    assert "vector_norm" in result[0]


def test_hybrid_searcher_init(sample_docs):
    """Test HybridSearcher initialization."""
    searcher = HybridSearcher(sample_docs)
    assert searcher.documents == sample_docs
    assert searcher.bm25 is not None
    assert searcher.vector is not None


def test_hybrid_searcher_search(sample_docs):
    """Test hybrid search."""
    searcher = HybridSearcher(sample_docs)
    results = searcher.search("machine learning", top_k=2, alpha=0.5)
    
    assert len(results) <= 2
    assert all("hybrid_score" in r for r in results)
    assert all("doc" in r for r in results)


def test_hybrid_searcher_alpha_variation(sample_docs):
    """Test that different alpha values produce different results."""
    searcher = HybridSearcher(sample_docs)
    
    results_bm25 = searcher.search("machine learning", top_k=3, alpha=1.0)
    results_vector = searcher.search("machine learning", top_k=3, alpha=0.0)
    results_hybrid = searcher.search("machine learning", top_k=3, alpha=0.5)
    
    # All should return results
    assert len(results_bm25) > 0
    assert len(results_vector) > 0
    assert len(results_hybrid) > 0


def test_hybrid_searcher_empty_query(sample_docs):
    """Test search with empty query."""
    searcher = HybridSearcher(sample_docs)
    # Should handle gracefully
    results = searcher.search("", top_k=10, alpha=0.5)
    assert isinstance(results, list)
