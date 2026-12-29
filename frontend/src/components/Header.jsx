import { RefreshCw } from "lucide-react";
import "./Header.css";

function Header({ onRefresh, refreshing }) {
  return (
    <header className="dashboard-header">
      <div className="header-title">
        <h1>Dashboard</h1>
        <p>Monitor and analyze your Azure DevOps pipelines.</p>
      </div>

      <div className="header-actions">
        <button
          className="header-refresh-button"
          onClick={onRefresh}
          disabled={refreshing}
        >
          <RefreshCw size={15} className={refreshing ? "spinning" : ""} />

          {refreshing ? "Refreshing..." : "Refresh"}
        </button>
      </div>
    </header>
  );
}

export default Header;
