import { useState, useEffect } from "react";
import { latencyData, topQueries, zeroResultQueries } from "@/lib/mockData";
import { getMetrics } from "@/api/search";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar,
} from "recharts";

interface MetricsData {
  total_queries: number;
  avg_latency_ms: number;
  min_latency_ms: number;
  max_latency_ms: number;
  top_queries: Array<{ query: string; count: number }>;
  zero_result_queries: Array<{ query: string; count: number; last_seen: string }>;
}

export default function KpiPage() {
  const [metrics, setMetrics] = useState<MetricsData | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const data = await getMetrics();
        setMetrics(data);
      } catch (err) {
        console.error("Failed to fetch metrics:", err);
        // Use empty metrics if backend not running
        setMetrics({
          total_queries: 0,
          avg_latency_ms: 0,
          min_latency_ms: 0,
          max_latency_ms: 0,
          top_queries: [],
          zero_result_queries: []
        });
      } finally {
        setLoading(false);
      }
    };

    fetchMetrics();
    // Refresh every 10 seconds
    const interval = setInterval(fetchMetrics, 10000);
    return () => clearInterval(interval);
  }, []);

  const currentP50 = latencyData[latencyData.length - 1].p50.toFixed(1);
  const currentP95 = latencyData[latencyData.length - 1].p95.toFixed(1);
  const totalVolume = latencyData.reduce((s, d) => s + d.volume, 0);
  const avgVolume = (totalVolume / latencyData.length).toFixed(0);

  const displayMetrics = metrics || {
    total_queries: 0,
    avg_latency_ms: 0,
    min_latency_ms: 0,
    max_latency_ms: 0,
    top_queries: topQueries,
    zero_result_queries: zeroResultQueries,
  };

  const backendNotRunning = !metrics || (metrics.total_queries === 0 && !loading);

  return (
    <div className="flex flex-col h-full overflow-auto p-4 gap-4">
      {backendNotRunning && (
        <div className="border border-yellow-500/30 bg-yellow-500/10 p-3 rounded">
          <div className="text-xs font-mono text-yellow-600">
            ⚠️ Backend not running. Start it with: <code className="bg-yellow-500/20 px-1">python -m uvicorn backend.app.main:app</code>
          </div>
        </div>
      )}
      {/* Stat cards */}
      <div className="grid grid-cols-4 gap-2">
        {[
          { label: "P50 LATENCY", value: `${displayMetrics.avg_latency_ms.toFixed(1)}ms`, sub: "average" },
          { label: "MAX LATENCY", value: `${displayMetrics.max_latency_ms.toFixed(1)}ms`, sub: "peak" },
          { label: "TOTAL QUERIES", value: displayMetrics.total_queries.toLocaleString(), sub: "all time" },
          { label: "TOP QUERIES", value: displayMetrics.top_queries.length, sub: "tracked" },
        ].map((s) => (
          <div key={s.label} className="border border-border bg-card p-3">
            <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest">{s.label}</div>
            <div className="text-2xl font-mono font-bold text-foreground mt-1">{s.value}</div>
            <div className="text-[10px] font-mono text-muted-foreground">{s.sub}</div>
          </div>
        ))}
      </div>

      {/* Latency chart */}
      <div className="border border-border bg-card p-3 flex-1 min-h-[220px]">
        <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">Latency Over Time (ms)</div>
        <ResponsiveContainer width="100%" height={200}>
          <LineChart data={latencyData}>
            <CartesianGrid stroke="hsl(0 0% 15%)" strokeDasharray="2 4" />
            <XAxis dataKey="date" tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <YAxis tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <Tooltip
              contentStyle={{ background: "hsl(0 0% 9%)", border: "1px solid hsl(0 0% 15%)", fontFamily: "Space Mono", fontSize: 11 }}
              labelStyle={{ color: "hsl(0 0% 45%)" }}
            />
            <Line type="monotone" dataKey="p50" stroke="hsl(135 100% 50%)" strokeWidth={1.5} dot={false} name="p50" />
            <Line type="monotone" dataKey="p95" stroke="hsl(0 0% 60%)" strokeWidth={1} dot={false} name="p95" strokeDasharray="4 2" />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Volume chart */}
      <div className="border border-border bg-card p-3 min-h-[180px]">
        <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">Request Volume</div>
        <ResponsiveContainer width="100%" height={150}>
          <BarChart data={latencyData}>
            <CartesianGrid stroke="hsl(0 0% 15%)" strokeDasharray="2 4" />
            <XAxis dataKey="date" tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <YAxis tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <Tooltip
              contentStyle={{ background: "hsl(0 0% 9%)", border: "1px solid hsl(0 0% 15%)", fontFamily: "Space Mono", fontSize: 11 }}
            />
            <Bar dataKey="volume" fill="hsl(135 100% 50%)" fillOpacity={0.3} stroke="hsl(135 100% 50%)" strokeWidth={1} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Bottom panels */}
      <div className="grid grid-cols-2 gap-2">
        {/* Top queries */}
        <div className="border border-border bg-card p-3">
          <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">Top Queries</div>
          <div className="space-y-0.5">
            {displayMetrics.top_queries.length === 0 ? (
              <div className="text-xs font-mono text-muted-foreground">No queries yet</div>
            ) : (
              displayMetrics.top_queries.map((q, i) => (
                <div key={q.query} className="flex items-center justify-between py-1 border-b border-border last:border-0">
                  <div className="flex items-center gap-2">
                    <span className="font-mono text-[10px] text-muted-foreground w-4">{i + 1}.</span>
                    <span className="font-mono text-xs text-foreground">{q.query}</span>
                  </div>
                  <span className="font-mono text-xs text-muted-foreground">{q.count}</span>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Zero-result queries */}
        <div className="border border-border bg-card p-3">
          <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">Zero-Result Queries</div>
          <div className="space-y-0.5">
            {displayMetrics.zero_result_queries.length === 0 ? (
              <div className="text-xs font-mono text-muted-foreground">No zero-result queries</div>
            ) : (
              displayMetrics.zero_result_queries.map((q) => (
                <div key={q.query} className="flex items-center justify-between py-1 border-b border-border last:border-0">
                  <span className="font-mono text-xs text-foreground">{q.query}</span>
                  <div className="flex items-center gap-3">
                    <span className="font-mono text-[10px] text-muted-foreground">{q.count}×</span>
                    <span className="font-mono text-[10px] text-muted-foreground">{new Date(q.last_seen).toLocaleDateString()}</span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
