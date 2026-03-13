import { experiments } from "@/lib/mockData";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from "recharts";

export default function EvalPage() {
  const best = experiments.reduce((a, b) => (a.ndcg_10 > b.ndcg_10 ? a : b));

  return (
    <div className="flex flex-col h-full overflow-auto p-4 gap-4">
      {/* Summary */}
      <div className="grid grid-cols-3 gap-2">
        <div className="border border-border bg-card p-3">
          <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest">Best nDCG@10</div>
          <div className="text-2xl font-mono font-bold text-primary mt-1">{best.ndcg_10.toFixed(3)}</div>
          <div className="text-[10px] font-mono text-muted-foreground">{best.id} · α={best.alpha}</div>
        </div>
        <div className="border border-border bg-card p-3">
          <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest">Experiments Run</div>
          <div className="text-2xl font-mono font-bold text-foreground mt-1">{experiments.length}</div>
          <div className="text-[10px] font-mono text-muted-foreground">since {experiments[0].timestamp.split("T")[0]}</div>
        </div>
        <div className="border border-border bg-card p-3">
          <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest">Latest Model</div>
          <div className="text-lg font-mono font-bold text-foreground mt-1">{best.model}</div>
          <div className="text-[10px] font-mono text-muted-foreground">{best.preprocessing}</div>
        </div>
      </div>

      {/* nDCG trend */}
      <div className="border border-border bg-card p-3 min-h-[240px]">
        <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">nDCG@10 Trend Across Experiments</div>
        <ResponsiveContainer width="100%" height={200}>
          <LineChart data={experiments}>
            <CartesianGrid stroke="hsl(0 0% 15%)" strokeDasharray="2 4" />
            <XAxis dataKey="id" tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <YAxis domain={[0.5, 0.9]} tick={{ fontSize: 10, fontFamily: "Space Mono", fill: "hsl(0 0% 45%)" }} tickLine={false} axisLine={false} />
            <Tooltip
              contentStyle={{ background: "hsl(0 0% 9%)", border: "1px solid hsl(0 0% 15%)", fontFamily: "Space Mono", fontSize: 11 }}
            />
            <Line type="monotone" dataKey="ndcg_10" stroke="hsl(135 100% 50%)" strokeWidth={2} dot={{ fill: "hsl(135 100% 50%)", r: 3 }} name="nDCG@10" />
            <Line type="monotone" dataKey="recall_10" stroke="hsl(200 100% 50%)" strokeWidth={1} dot={false} name="Recall@10" strokeDasharray="4 2" />
            <Line type="monotone" dataKey="mrr_10" stroke="hsl(0 0% 50%)" strokeWidth={1} dot={false} name="MRR@10" strokeDasharray="2 2" />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Experiment table */}
      <div className="border border-border bg-card p-3">
        <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2">Experiment Log</div>
        <div className="overflow-x-auto">
          <table className="w-full text-xs font-mono">
            <thead>
              <tr className="border-b border-border text-muted-foreground text-left">
                <th className="py-1.5 pr-3">ID</th>
                <th className="py-1.5 pr-3">Commit</th>
                <th className="py-1.5 pr-3">Alpha</th>
                <th className="py-1.5 pr-3">Model</th>
                <th className="py-1.5 pr-3">Preprocessing</th>
                <th className="py-1.5 pr-3 text-right">nDCG@10</th>
                <th className="py-1.5 pr-3 text-right">Recall@10</th>
                <th className="py-1.5 text-right">MRR@10</th>
              </tr>
            </thead>
            <tbody>
              {experiments.map((e) => (
                <tr key={e.id} className="border-b border-border last:border-0 hover:bg-secondary transition-none">
                  <td className="py-1.5 pr-3 text-foreground">{e.id}</td>
                  <td className="py-1.5 pr-3 text-muted-foreground">{e.commit}</td>
                  <td className="py-1.5 pr-3">{e.alpha}</td>
                  <td className="py-1.5 pr-3 text-muted-foreground">{e.model}</td>
                  <td className="py-1.5 pr-3 text-muted-foreground">{e.preprocessing}</td>
                  <td className="py-1.5 pr-3 text-right text-primary">{e.ndcg_10.toFixed(3)}</td>
                  <td className="py-1.5 pr-3 text-right">{e.recall_10.toFixed(3)}</td>
                  <td className="py-1.5 text-right">{e.mrr_10.toFixed(3)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
