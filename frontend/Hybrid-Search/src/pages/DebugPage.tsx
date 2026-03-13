import { useState } from "react";
import { errorLogs, type ErrorLog } from "@/lib/mockData";

const severityColors: Record<ErrorLog["severity"], string> = {
  ERROR: "text-destructive",
  WARNING: "text-warning",
  INFO: "text-primary",
  DEBUG: "text-muted-foreground",
};

export default function DebugPage() {
  const [severityFilter, setSeverityFilter] = useState<string>("ALL");
  const [expandedId, setExpandedId] = useState<string | null>(null);

  const severities = ["ALL", "ERROR", "WARNING", "INFO", "DEBUG"];

  const filtered = severityFilter === "ALL"
    ? errorLogs
    : errorLogs.filter((l) => l.severity === severityFilter);

  const counts = {
    ERROR: errorLogs.filter((l) => l.severity === "ERROR").length,
    WARNING: errorLogs.filter((l) => l.severity === "WARNING").length,
    INFO: errorLogs.filter((l) => l.severity === "INFO").length,
    DEBUG: errorLogs.filter((l) => l.severity === "DEBUG").length,
  };

  return (
    <div className="flex flex-col h-full overflow-hidden">
      {/* Filters */}
      <div className="border-b border-border p-3 flex items-center gap-4">
        <div className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest">Severity</div>
        <div className="flex gap-1">
          {severities.map((s) => (
            <button
              key={s}
              onClick={() => setSeverityFilter(s)}
              className={`px-2 py-0.5 text-[11px] font-mono border transition-none ${
                severityFilter === s
                  ? "border-primary text-primary"
                  : "border-border text-muted-foreground hover:text-foreground"
              }`}
            >
              {s}
              {s !== "ALL" && <span className="ml-1 text-muted-foreground">({counts[s as keyof typeof counts]})</span>}
            </button>
          ))}
        </div>
      </div>

      {/* Log stream */}
      <div className="flex-1 overflow-auto p-3 font-mono text-xs">
        {filtered.map((log) => (
          <div key={log.id} className="border-b border-border py-1.5">
            <div
              className="flex items-start gap-3 cursor-pointer hover:bg-secondary transition-none px-1"
              onClick={() => setExpandedId(expandedId === log.id ? null : log.id)}
            >
              <span className="text-muted-foreground w-[140px] shrink-0">
                {new Date(log.timestamp).toLocaleString("en-US", {
                  month: "short", day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false,
                })}
              </span>
              <span className={`w-[60px] shrink-0 font-bold ${severityColors[log.severity]}`}>
                {log.severity}
              </span>
              <span className="text-foreground flex-1">{log.message}</span>
              {log.request_id && (
                <span className="text-muted-foreground shrink-0">{log.request_id}</span>
              )}
            </div>
            {expandedId === log.id && log.stack_trace && (
              <pre className="mt-1 ml-[203px] p-2 bg-secondary text-muted-foreground text-[10px] whitespace-pre-wrap border border-border">
                {log.stack_trace}
              </pre>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
