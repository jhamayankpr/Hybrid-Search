// Mock data simulating backend API responses

export interface SearchResult {
  doc_id: string;
  title: string;
  text: string;
  source: string;
  bm25_score: number;
  vector_score: number;
  hybrid_score: number;
  highlights: string[];
}

export interface QueryLog {
  request_id: string;
  query: string;
  latency_ms: number;
  top_k: number;
  alpha: number;
  result_count: number;
  timestamp: string;
  error?: string;
}

export interface Experiment {
  id: string;
  timestamp: string;
  commit: string;
  alpha: number;
  model: string;
  preprocessing: string;
  ndcg_10: number;
  recall_10: number;
  mrr_10: number;
}

export interface ErrorLog {
  id: string;
  timestamp: string;
  severity: "ERROR" | "WARNING" | "INFO" | "DEBUG";
  message: string;
  request_id?: string;
  stack_trace?: string;
}

export const mockSearchResults: SearchResult[] = [
  {
    doc_id: "doc_0042",
    title: "Quantum Computing Fundamentals",
    text: "Quantum computing leverages quantum mechanical phenomena such as superposition and entanglement to process information. Unlike classical bits, qubits can exist in multiple states simultaneously, enabling parallel computation at an unprecedented scale.",
    source: "arxiv_papers",
    bm25_score: 0.847,
    vector_score: 0.912,
    hybrid_score: 0.883,
    highlights: ["quantum mechanical phenomena", "superposition and entanglement", "parallel computation"],
  },
  {
    doc_id: "doc_0187",
    title: "Introduction to Quantum Algorithms",
    text: "Shor's algorithm and Grover's algorithm represent foundational quantum algorithms. Shor's algorithm efficiently factors large integers, while Grover's algorithm provides quadratic speedup for unstructured search problems.",
    source: "textbooks",
    bm25_score: 0.723,
    vector_score: 0.856,
    hybrid_score: 0.795,
    highlights: ["quantum algorithms", "Shor's algorithm", "Grover's algorithm"],
  },
  {
    doc_id: "doc_0301",
    title: "Decoherence in Quantum Systems",
    text: "Decoherence remains one of the primary challenges in building practical quantum computers. Environmental interactions cause quantum states to lose their coherence, effectively destroying the quantum information stored in qubits.",
    source: "research_notes",
    bm25_score: 0.654,
    vector_score: 0.789,
    hybrid_score: 0.727,
    highlights: ["Decoherence", "quantum computers", "quantum information"],
  },
  {
    doc_id: "doc_0089",
    title: "Quantum Error Correction Codes",
    text: "Quantum error correction is essential for fault-tolerant quantum computation. The surface code and Steane code are among the most studied approaches, each offering different trade-offs between overhead and error threshold.",
    source: "arxiv_papers",
    bm25_score: 0.598,
    vector_score: 0.701,
    hybrid_score: 0.653,
    highlights: ["error correction", "fault-tolerant", "surface code"],
  },
  {
    doc_id: "doc_0215",
    title: "Quantum Machine Learning Overview",
    text: "The intersection of quantum computing and machine learning promises exponential speedups for certain learning tasks. Variational quantum eigensolvers and quantum kernel methods are active areas of research.",
    source: "survey_papers",
    bm25_score: 0.512,
    vector_score: 0.834,
    hybrid_score: 0.685,
    highlights: ["quantum computing", "machine learning", "exponential speedups"],
  },
];

// Generate time-series data for KPI charts
function generateLatencyData(days: number) {
  const data = [];
  const now = Date.now();
  for (let i = days; i >= 0; i--) {
    const ts = new Date(now - i * 86400000);
    data.push({
      date: ts.toISOString().split("T")[0],
      p50: 35 + Math.random() * 25,
      p95: 120 + Math.random() * 80,
      volume: Math.floor(80 + Math.random() * 200),
    });
  }
  return data;
}

export const latencyData = generateLatencyData(30);

export const topQueries = [
  { query: "quantum computing", count: 342 },
  { query: "machine learning algorithms", count: 287 },
  { query: "neural network architecture", count: 234 },
  { query: "natural language processing", count: 198 },
  { query: "reinforcement learning", count: 176 },
  { query: "graph neural networks", count: 153 },
  { query: "transformer models", count: 141 },
  { query: "computer vision", count: 128 },
];

export const zeroResultQueries = [
  { query: "flux capacitor schematics", count: 12, last_seen: "2026-03-13T02:14:00Z" },
  { query: "perpetual motion machine", count: 8, last_seen: "2026-03-12T18:33:00Z" },
  { query: "unobtainium properties", count: 6, last_seen: "2026-03-12T09:21:00Z" },
  { query: "dilithium crystal synthesis", count: 5, last_seen: "2026-03-11T14:45:00Z" },
  { query: "ansible protocol specs", count: 3, last_seen: "2026-03-10T22:10:00Z" },
];

export const experiments: Experiment[] = [
  { id: "exp_001", timestamp: "2026-03-08T10:00:00Z", commit: "a3f21c8", alpha: 0.3, model: "all-MiniLM-L6-v2", preprocessing: "basic", ndcg_10: 0.612, recall_10: 0.540, mrr_10: 0.580 },
  { id: "exp_002", timestamp: "2026-03-09T11:30:00Z", commit: "b7e44d1", alpha: 0.5, model: "all-MiniLM-L6-v2", preprocessing: "basic", ndcg_10: 0.687, recall_10: 0.620, mrr_10: 0.645 },
  { id: "exp_003", timestamp: "2026-03-10T09:15:00Z", commit: "c1a82f3", alpha: 0.5, model: "all-MiniLM-L6-v2", preprocessing: "sentence_split", ndcg_10: 0.723, recall_10: 0.680, mrr_10: 0.701 },
  { id: "exp_004", timestamp: "2026-03-11T14:00:00Z", commit: "d9f03a7", alpha: 0.6, model: "all-mpnet-base-v2", preprocessing: "sentence_split", ndcg_10: 0.756, recall_10: 0.710, mrr_10: 0.738 },
  { id: "exp_005", timestamp: "2026-03-12T16:45:00Z", commit: "e2b71c9", alpha: 0.65, model: "all-mpnet-base-v2", preprocessing: "sentence_split+lowercase", ndcg_10: 0.789, recall_10: 0.750, mrr_10: 0.772 },
  { id: "exp_006", timestamp: "2026-03-13T08:00:00Z", commit: "f4d88e2", alpha: 0.7, model: "all-mpnet-base-v2", preprocessing: "sentence_split+lowercase", ndcg_10: 0.801, recall_10: 0.768, mrr_10: 0.784 },
];

export const errorLogs: ErrorLog[] = [
  { id: "log_001", timestamp: "2026-03-13T03:42:11Z", severity: "ERROR", message: "Vector index dimension mismatch: expected 384, got 768", request_id: "req_a8f3", stack_trace: "File 'app/search/vector.py', line 45, in query_vector_index\n  raise DimensionMismatchError(f'expected {meta.dim}, got {vec.shape[0]}')" },
  { id: "log_002", timestamp: "2026-03-13T03:41:55Z", severity: "WARNING", message: "BM25 index stale: corpus hash mismatch (rebuild recommended)", request_id: "req_a8f2" },
  { id: "log_003", timestamp: "2026-03-13T03:40:02Z", severity: "ERROR", message: "SQLite write failed: table query_logs has no column named 'feedback_score'", request_id: "req_a8f0", stack_trace: "File 'app/db/logger.py', line 78, in log_query\n  cursor.execute(INSERT_SQL, params)\nsqlite3.OperationalError: table query_logs has no column named 'feedback_score'" },
  { id: "log_004", timestamp: "2026-03-13T02:15:33Z", severity: "WARNING", message: "Query returned 0 results: 'flux capacitor schematics'", request_id: "req_a7e1" },
  { id: "log_005", timestamp: "2026-03-13T01:58:00Z", severity: "INFO", message: "Index rebuild completed in 34.2s (384 documents, model=all-mpnet-base-v2)" },
  { id: "log_006", timestamp: "2026-03-13T01:22:14Z", severity: "DEBUG", message: "Hybrid scoring: alpha=0.65, bm25_norm=minmax, vector_norm=l2" },
  { id: "log_007", timestamp: "2026-03-12T23:45:00Z", severity: "ERROR", message: "Division by zero in BM25 normalization: all scores equal (0.0)", request_id: "req_a7b3", stack_trace: "File 'app/search/hybrid.py', line 32, in normalize_scores\n  return (scores - min_s) / (max_s - min_s)\nZeroDivisionError: float division by zero" },
  { id: "log_008", timestamp: "2026-03-12T22:10:00Z", severity: "WARNING", message: "Rate limit exceeded for IP 192.168.1.42 (>100 req/min)", request_id: "req_a799" },
  { id: "log_009", timestamp: "2026-03-12T21:30:00Z", severity: "INFO", message: "Server started on 0.0.0.0:8000 (CPU mode, workers=4)" },
  { id: "log_010", timestamp: "2026-03-12T20:00:00Z", severity: "DEBUG", message: "Loading BM25 index from data/index/bm25/index.pkl (corpus_size=384)" },
];
