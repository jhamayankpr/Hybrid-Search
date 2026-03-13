import json
import numpy as np
import csv
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime, timezone
import subprocess


def dcg(scores: List[float]) -> float:
    """Calculate Discounted Cumulative Gain."""
    return sum(s / np.log2(i + 2) for i, s in enumerate(scores))


def ndcg(predicted_relevance: List[float], ideal_relevance: List[float]) -> float:
    """Calculate Normalized Discounted Cumulative Gain."""
    if not ideal_relevance or sum(ideal_relevance) == 0:
        return 0.0
    
    ideal_sorted = sorted(ideal_relevance, reverse=True)
    dcg_score = dcg(predicted_relevance)
    idcg_score = dcg(ideal_sorted)
    
    return dcg_score / idcg_score if idcg_score > 0 else 0.0


def recall_at_k(retrieved: List[str], relevant: List[str], k: int) -> float:
    """Calculate Recall@K."""
    if not relevant:
        return 0.0
    
    retrieved_k = set(retrieved[:k])
    relevant_set = set(relevant)
    
    return len(retrieved_k & relevant_set) / len(relevant_set)


def mrr(retrieved: List[str], relevant: List[str]) -> float:
    """Calculate Mean Reciprocal Rank."""
    for i, doc_id in enumerate(retrieved):
        if doc_id in relevant:
            return 1.0 / (i + 1)
    return 0.0


def evaluate_query(query: str, retrieved_docs: List[str], qrels: Dict[str, int], k: int = 10) -> Dict[str, float]:
    """Evaluate a single query."""
    # Get relevance scores for retrieved docs
    predicted_relevance = [qrels.get(doc_id, 0) for doc_id in retrieved_docs[:k]]
    
    # Get all relevant docs
    relevant_docs = [doc_id for doc_id, rel in qrels.items() if rel > 0]
    ideal_relevance = [qrels.get(doc_id, 0) for doc_id in relevant_docs]
    
    return {
        "ndcg@10": ndcg(predicted_relevance, ideal_relevance),
        "recall@10": recall_at_k(retrieved_docs, relevant_docs, k),
        "mrr": mrr(retrieved_docs, relevant_docs)
    }


def run_evaluation(queries_file: str, qrels_file: str, searcher, alpha: float = 0.5) -> Dict[str, Any]:
    """Run full evaluation on query set."""
    # Load queries
    with open(queries_file, 'r') as f:
        queries = [json.loads(line) for line in f]
    
    # Load qrels
    with open(qrels_file, 'r') as f:
        qrels_data = json.load(f)
    
    results = []
    
    for query_obj in queries:
        query_id = query_obj["query_id"]
        query_text = query_obj["query"]
        
        # Get search results
        search_results = searcher.search(query_text, top_k=10, alpha=alpha)
        retrieved_docs = [r["doc"]["doc_id"] for r in search_results]
        
        # Get qrels for this query
        query_qrels = qrels_data.get(query_id, {})
        
        # Evaluate
        metrics = evaluate_query(query_text, retrieved_docs, query_qrels, k=10)
        metrics["query_id"] = query_id
        metrics["query"] = query_text
        
        results.append(metrics)
    
    # Aggregate metrics
    avg_ndcg = np.mean([r["ndcg@10"] for r in results])
    avg_recall = np.mean([r["recall@10"] for r in results])
    avg_mrr = np.mean([r["mrr"] for r in results])
    
    return {
        "avg_ndcg@10": avg_ndcg,
        "avg_recall@10": avg_recall,
        "avg_mrr": avg_mrr,
        "per_query": results
    }


def save_experiment(metrics: Dict[str, Any], alpha: float, notes: str = ""):
    """Save experiment results to CSV."""
    project_root = Path(__file__).parent.parent.parent
    output_file = project_root / "data/metrics/experiments.csv"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Get git commit hash
    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"]).decode().strip()
    except:
        commit = "unknown"
    
    # Check if file exists
    file_exists = output_file.exists()
    
    with open(output_file, 'a', newline='') as f:
        writer = csv.writer(f)
        
        if not file_exists:
            writer.writerow(["timestamp", "commit", "alpha", "ndcg@10", "recall@10", "mrr", "notes"])
        
        writer.writerow([
            datetime.now(timezone.utc).isoformat(),
            commit,
            alpha,
            metrics["avg_ndcg@10"],
            metrics["avg_recall@10"],
            metrics["avg_mrr"],
            notes
        ])


if __name__ == "__main__":
    import argparse
    import sys
    from .search.hybrid import HybridSearcher
    
    # Resolve paths from project root
    project_root = Path(__file__).parent.parent.parent
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--queries", default=str(project_root / "data/eval/queries.jsonl"))
    parser.add_argument("--qrels", default=str(project_root / "data/eval/qrels.json"))
    parser.add_argument("--alpha", type=float, default=0.5)
    parser.add_argument("--notes", default="")
    args = parser.parse_args()
    
    # Load documents
    docs_file = project_root / "data/processed/docs.jsonl"
    with open(docs_file, 'r') as f:
        documents = [json.loads(line) for line in f]
    
    # Initialize searcher
    searcher = HybridSearcher(documents)
    
    # Run evaluation
    results = run_evaluation(args.queries, args.qrels, searcher, args.alpha)
    
    print(f"\nEvaluation Results (alpha={args.alpha}):")
    print(f"  nDCG@10:   {results['avg_ndcg@10']:.4f}")
    print(f"  Recall@10: {results['avg_recall@10']:.4f}")
    print(f"  MRR:       {results['avg_mrr']:.4f}")
    
    # Save to experiments
    save_experiment(results, args.alpha, args.notes)
    print(f"\n✅ Results saved to data/metrics/experiments.csv")
