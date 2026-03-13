import os
import json
from pathlib import Path
from datetime import datetime, timezone

# Resolve paths from project root
PROJECT_ROOT = Path(__file__).parent.parent.parent
RAW = PROJECT_ROOT / "data/raw"
OUT = PROJECT_ROOT / "data/processed/docs.jsonl"

def clean(text):
    return " ".join(text.split())

def ingest():
    docs = []

    for file in RAW.glob("*"):
        if file.suffix not in [".txt", ".md"]:
            continue

        with open(file, "r", encoding="utf-8") as f:
            text = clean(f.read())

        docs.append({
            "doc_id": file.stem,
            "title": file.stem,
            "text": text,
            "source": str(file),
            "created_at": datetime.now(timezone.utc).isoformat()
        })

    OUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUT, "w") as f:
        for d in docs:
            f.write(json.dumps(d) + "\n")

    print(f"✅ Documents processed: {len(docs)}")


if __name__ == "__main__":
    ingest()