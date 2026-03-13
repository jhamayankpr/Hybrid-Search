import { useState } from "react";
import { Link, useLocation } from "react-router-dom";
import { Search, BarChart3, FlaskConical, Terminal, ChevronLeft, ChevronRight, Zap } from "lucide-react";

const navItems = [
  { path: "/", icon: Search, label: "Search" },
  { path: "/kpi", icon: BarChart3, label: "KPIs" },
  { path: "/eval", icon: FlaskConical, label: "Evaluation" },
  { path: "/debug", icon: Terminal, label: "Debug" },
];

export default function AppSidebar() {
  const [collapsed, setCollapsed] = useState(false);
  const location = useLocation();

  return (
    <aside
      className={`flex flex-col border-r border-border bg-sidebar transition-none ${collapsed ? "w-14" : "w-48"}`}
    >
      <div className="flex items-center gap-2 border-b border-border px-3 py-3">
        <Zap size={20} className="text-primary flex-shrink-0" />
        {!collapsed && (
          <span className="font-mono text-sm font-bold text-primary tracking-wider">
            HYBRID SEARCH
          </span>
        )}
        <button
          onClick={() => setCollapsed(!collapsed)}
          className="ml-auto text-muted-foreground hover:text-foreground"
        >
          {collapsed ? <ChevronRight size={16} /> : <ChevronLeft size={16} />}
        </button>
      </div>

      <nav className="flex flex-col gap-0.5 p-1 flex-1">
        {navItems.map((item) => {
          const active = location.pathname === item.path;
          return (
            <Link
              key={item.path}
              to={item.path}
              className={`flex items-center gap-2 px-3 py-2 text-sm font-body transition-none ${
                active
                  ? "bg-sidebar-accent text-primary"
                  : "text-muted-foreground hover:text-foreground hover:bg-sidebar-accent"
              }`}
            >
              <item.icon size={16} />
              {!collapsed && <span>{item.label}</span>}
            </Link>
          );
        })}
      </nav>

      <div className="border-t border-border px-3 py-2">
        {!collapsed && (
          <div className="font-mono text-[10px] text-muted-foreground">
            <div>v1.0.0 · Hybrid Search</div>
            <div className="flex items-center gap-1 mt-0.5">
              <span className="inline-block w-1.5 h-1.5 bg-primary" />
              API CONNECTED
            </div>
          </div>
        )}
      </div>
    </aside>
  );
}
