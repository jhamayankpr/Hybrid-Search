#!/usr/bin/env python
"""Wrapper to run evaluation from project root."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from backend.app.eval import run_evaluation, save_experiment
from backend.app.search.hybrid import HybridSearcher
import json
import argparse

if __name__ == "__main__":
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
