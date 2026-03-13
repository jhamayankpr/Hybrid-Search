import pytest
from app.eval import dcg, ndcg, recall_at_k, mrr


def test_dcg_basic():
    """Test DCG calculation."""
    scores = [3, 2, 1, 0]
    result = dcg(scores)
    
    assert result > 0
    # DCG = 3/log2(2) + 2/log2(3) + 1/log2(4) + 0/log2(5)
    expected = 3/1 + 2/1.585 + 1/2 + 0/2.322
    assert abs(result - expected) < 0.01


def test_ndcg_perfect():
    """Test nDCG with perfect ranking."""
    predicted = [3, 2, 1, 0]
    ideal = [3, 2, 1, 0]
    
    result = ndcg(predicted, ideal)
    
    assert result == 1.0  # Perfect ranking


def test_ndcg_worst():
    """Test nDCG with worst ranking."""
    predicted = [0, 1, 2, 3]
    ideal = [3, 2, 1, 0]
    
    result = ndcg(predicted, ideal)
    
    assert result < 1.0  # Imperfect ranking


def test_ndcg_empty():
    """Test nDCG with empty relevance."""
    predicted = [0, 0, 0]
    ideal = [0, 0, 0]
    
    result = ndcg(predicted, ideal)
    
    assert result == 0.0


def test_recall_at_k_perfect():
    """Test Recall@K with perfect retrieval."""
    retrieved = ["doc1", "doc2", "doc3"]
    relevant = ["doc1", "doc2", "doc3"]
    
    result = recall_at_k(retrieved, relevant, k=3)
    
    assert result == 1.0


def test_recall_at_k_partial():
    """Test Recall@K with partial retrieval."""
    retrieved = ["doc1", "doc2", "doc4"]
    relevant = ["doc1", "doc2", "doc3"]
    
    result = recall_at_k(retrieved, relevant, k=3)
    
    assert result == 2/3  # 2 out of 3 relevant docs retrieved


def test_recall_at_k_empty():
    """Test Recall@K with no relevant docs."""
    retrieved = ["doc1", "doc2"]
    relevant = []
    
    result = recall_at_k(retrieved, relevant, k=2)
    
    assert result == 0.0


def test_mrr_first_position():
    """Test MRR when relevant doc is first."""
    retrieved = ["doc1", "doc2", "doc3"]
    relevant = ["doc1"]
    
    result = mrr(retrieved, relevant)
    
    assert result == 1.0


def test_mrr_second_position():
    """Test MRR when relevant doc is second."""
    retrieved = ["doc1", "doc2", "doc3"]
    relevant = ["doc2"]
    
    result = mrr(retrieved, relevant)
    
    assert result == 0.5


def test_mrr_not_found():
    """Test MRR when no relevant doc found."""
    retrieved = ["doc1", "doc2", "doc3"]
    relevant = ["doc4"]
    
    result = mrr(retrieved, relevant)
    
    assert result == 0.0
