import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

# Resolve DB path from project root
PROJECT_ROOT = Path(__file__).parent.parent.parent
DB_PATH = PROJECT_ROOT / "data/metrics/queries.db"


def init_db():
    """Initialize SQLite database with schema."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Query logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS query_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id TEXT NOT NULL,
            query TEXT NOT NULL,
            latency_ms REAL NOT NULL,
            top_k INTEGER NOT NULL,
            alpha REAL NOT NULL,
            result_count INTEGER NOT NULL,
            timestamp TEXT NOT NULL,
            error TEXT
        )
    """)
    
    # Create indexes for performance
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_timestamp ON query_logs(timestamp)
    """)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_query ON query_logs(query)
    """)
    
    conn.commit()
    conn.close()


def log_query(
    request_id: str,
    query: str,
    latency_ms: float,
    top_k: int,
    alpha: float,
    result_count: int,
    error: Optional[str] = None
):
    """Log a search query to database."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO query_logs 
        (request_id, query, latency_ms, top_k, alpha, result_count, timestamp, error)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        request_id,
        query,
        latency_ms,
        top_k,
        alpha,
        result_count,
        datetime.utcnow().isoformat(),
        error
    ))
    
    conn.commit()
    conn.close()


def get_metrics() -> Dict[str, Any]:
    """Get aggregated metrics from query logs."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Total queries
    cursor.execute("SELECT COUNT(*) FROM query_logs")
    total_queries = cursor.fetchone()[0]
    
    # Latency stats
    cursor.execute("""
        SELECT 
            AVG(latency_ms) as avg_latency,
            MIN(latency_ms) as min_latency,
            MAX(latency_ms) as max_latency
        FROM query_logs
    """)
    latency_stats = cursor.fetchone()
    
    # Top queries
    cursor.execute("""
        SELECT query, COUNT(*) as count
        FROM query_logs
        GROUP BY query
        ORDER BY count DESC
        LIMIT 10
    """)
    top_queries = [{"query": row[0], "count": row[1]} for row in cursor.fetchall()]
    
    # Zero-result queries
    cursor.execute("""
        SELECT query, COUNT(*) as count, MAX(timestamp) as last_seen
        FROM query_logs
        WHERE result_count = 0
        GROUP BY query
        ORDER BY count DESC
        LIMIT 10
    """)
    zero_result_queries = [
        {"query": row[0], "count": row[1], "last_seen": row[2]}
        for row in cursor.fetchall()
    ]
    
    conn.close()
    
    return {
        "total_queries": total_queries,
        "avg_latency_ms": latency_stats[0] if latency_stats[0] else 0,
        "min_latency_ms": latency_stats[1] if latency_stats[1] else 0,
        "max_latency_ms": latency_stats[2] if latency_stats[2] else 0,
        "top_queries": top_queries,
        "zero_result_queries": zero_result_queries
    }


def get_recent_logs(limit: int = 100) -> List[Dict[str, Any]]:
    """Get recent query logs."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT request_id, query, latency_ms, top_k, alpha, result_count, timestamp, error
        FROM query_logs
        ORDER BY timestamp DESC
        LIMIT ?
    """, (limit,))
    
    logs = []
    for row in cursor.fetchall():
        logs.append({
            "request_id": row[0],
            "query": row[1],
            "latency_ms": row[2],
            "top_k": row[3],
            "alpha": row[4],
            "result_count": row[5],
            "timestamp": row[6],
            "error": row[7]
        })
    
    conn.close()
    return logs
