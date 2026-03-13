const API_URL = "http://localhost:8000";

export interface SearchResult {
  doc: {
    doc_id: string;
    title: string;
    text: string;
    source: string;
    created_at: string;
  };
  bm25_score: number;
  vector_score: number;
  hybrid_score: number;
  bm25_norm: number;
  vector_norm: number;
  highlights: string[];
}

export interface SearchResponse {
  results: SearchResult[];
  query: string;
  top_k: number;
  alpha: number;
  latency_ms: number;
  request_id: string;
}

export async function searchQuery(
  query: string,
  top_k: number = 10,
  alpha: number = 0.5
): Promise<SearchResponse> {
  try {
    const res = await fetch(`${API_URL}/search`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        query,
        top_k,
        alpha
      })
    });

    if (!res.ok) {
      const error = await res.json().catch(() => ({ detail: res.statusText }));
      throw new Error(error.detail || `Search failed: ${res.statusText}`);
    }

    return res.json();
  } catch (error) {
    if (error instanceof TypeError && error.message.includes("fetch")) {
      throw new Error("Backend not running. Please start the backend with: python -m uvicorn backend.app.main:app");
    }
    throw error;
  }
}

export async function getMetrics() {
  try {
    const res = await fetch(`${API_URL}/metrics`);
    
    if (!res.ok) {
      throw new Error(`Failed to fetch metrics: ${res.statusText}`);
    }
    
    return res.json();
  } catch (error) {
    if (error instanceof TypeError) {
      return {
        total_queries: 0,
        avg_latency_ms: 0,
        min_latency_ms: 0,
        max_latency_ms: 0,
        top_queries: [],
        zero_result_queries: []
      };
    }
    throw error;
  }
}

export async function getLogs(limit: number = 100) {
  try {
    const res = await fetch(`${API_URL}/logs?limit=${limit}`);
    
    if (!res.ok) {
      throw new Error(`Failed to fetch logs: ${res.statusText}`);
    }
    
    return res.json();
  } catch (error) {
    if (error instanceof TypeError) {
      return [];
    }
    throw error;
  }
}