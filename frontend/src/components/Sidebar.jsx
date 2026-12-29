import { LayoutDashboard, GitBranch, History, Activity } from "lucide-react";

import "./Sidebar.css";

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">
          <Activity size={23} />
        </div>

        <div>
          <h2>Pipeline Analyzer</h2>
          <span>DEVOPS TOOLKIT</span>
        </div>
      </div>

      <div className="sidebar-menu">
        <p className="menu-label">WORKSPACE</p>

        <nav>
          <a href="#dashboard" className="sidebar-link active">
            <LayoutDashboard size={18} />
            <span>Dashboard</span>
          </a>

          <a href="#pipelines" className="sidebar-link">
            <GitBranch size={18} />
            <span>Pipelines</span>
          </a>

          <a href="#history" className="sidebar-link">
            <History size={18} />
            <span>Analysis History</span>
          </a>
        </nav>
      </div>

      <div className="sidebar-footer">
        <div className="sidebar-footer-indicator" />
        <span>Pipeline Analyzer</span>
        <span className="version-label">v1.0</span>
      </div>
    </aside>
  );
}

export default Sidebar;
