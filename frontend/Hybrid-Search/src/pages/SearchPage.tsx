import { useState } from "react";
import { Search } from "lucide-react";
import { searchQuery, type SearchResult } from "@/api/search";

export default function SearchPage() {
  const [query, setQuery] = useState("");
  const [alpha, setAlpha] = useState(0.65);
  const [topK, setTopK] = useState(10);
  const [results, setResults] = useState<SearchResult[]>([]);
  const [searched, setSearched] = useState(false);
  const [latency, setLatency] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearch = async () => {
    if (!query.trim()) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await searchQuery(query, topK, alpha);
      setResults(response.results);
      setLatency(response.latency_ms);
      setSearched(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Search failed");
      setResults([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* Search bar */}
      <div className="border-b border-border p-4">
        <div className="flex gap-2 items-end">
          <div className="flex-1">
            <label className="block text-[10px] font-mono text-muted-foreground mb-1 uppercase tracking-widest">Query</label>
            <div className="flex items-center border border-border bg-card">
              <span className="px-2 text-primary font-mono text-sm">›</span>
              <input
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && handleSearch()}
                placeholder="Enter search query..."
                className="flex-1 bg-transparent px-2 py-2 text-sm font-mono text-foreground placeholder:text-muted-foreground outline-none"
                disabled={loading}
              />
            </div>
          </div>
          <div className="w-24">
            <label className="block text-[10px] font-mono text-muted-foreground mb-1 uppercase tracking-widest">Alpha</label>
            <input
              type="number"
              min={0} max={1} step={0.05}
              value={alpha}
              onChange={(e) => setAlpha(parseFloat(e.target.value))}
              className="w-full border border-border bg-card px-2 py-2 text-sm font-mono text-foreground outline-none"
              disabled={loading}
            />
          </div>
          <div className="w-20">
            <label className="block text-[10px] font-mono text-muted-foreground mb-1 uppercase tracking-widest">Top K</label>
            <input
              type="number"
              min={1} max={100}
              value={topK}
              onChange={(e) => setTopK(parseInt(e.target.value))}
              className="w-full border border-border bg-card px-2 py-2 text-sm font-mono text-foreground outline-none"
              disabled={loading}
            />
          </div>
          <button
            onClick={handleSearch}
            disabled={loading}
            className="flex items-center gap-1.5 bg-primary text-primary-foreground px-4 py-2 font-mono text-sm font-bold hover:opacity-90 transition-none disabled:opacity-50"
          >
            <Search size={14} />
            {loading ? "..." : "SEARCH"}
          </button>
        </div>
        {error && (
          <div className="mt-2 text-xs font-mono text-red-500 bg-red-500/10 p-2 rounded border border-red-500/30">
            ⚠️ {error}
          </div>
        )}
        {searched && !error && (
          <div className="mt-2 flex gap-4 text-[11px] font-mono text-muted-foreground">
            <span>{results.length} results</span>
            <span>latency: {latency.toFixed(1)}ms</span>
            <span>alpha: {alpha}</span>
            <span>scoring: α·BM25 + (1-α)·vector</span>
          </div>
        )}
      </div>

      {/* Results */}
      <div className="flex-1 overflow-auto p-4">
        {!searched && !loading && (
          <div className="flex items-center justify-center h-full text-muted-foreground font-mono text-sm">
            <span className="animate-blink mr-1">▮</span> awaiting query
          </div>
        )}
        {loading && (
          <div className="flex items-center justify-center h-full text-muted-foreground font-mono text-sm">
            <span className="animate-pulse">Searching...</span>
          </div>
        )}
        {results.map((r, i) => (
          <div key={r.doc.doc_id} className="border border-border bg-card mb-2 p-3">
            <div className="flex items-baseline justify-between mb-1">
              <div className="flex items-baseline gap-2">
                <span className="font-mono text-xs text-muted-foreground">#{i + 1}</span>
                <span className="font-mono text-sm font-bold text-foreground">{r.doc.title}</span>
                <span className="font-mono text-[10px] text-muted-foreground">{r.doc.doc_id}</span>
              </div>
              <span className="font-mono text-xs text-muted-foreground">{r.doc.source}</span>
            </div>
            <p className="text-sm text-secondary-foreground mb-2 leading-relaxed">{r.doc.text}</p>
            {/* Score breakdown */}
            <div className="flex gap-4 text-[11px] font-mono">
              <span className="text-primary">hybrid: {r.hybrid_score.toFixed(3)}</span>
              <span className="text-muted-foreground">bm25: {r.bm25_score.toFixed(3)}</span>
              <span className="text-muted-foreground">vector: {r.vector_score.toFixed(3)}</span>
            </div>
            {/* Highlights */}
            {r.highlights && r.highlights.length > 0 && (
              <div className="flex gap-1.5 mt-1.5 flex-wrap">
                {r.highlights.map((h, idx) => (
                  <span key={idx} className="border border-border px-1.5 py-0.5 text-[10px] font-mono text-muted-foreground">
                    {h}
                  </span>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
