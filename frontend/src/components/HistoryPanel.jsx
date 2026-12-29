function formatTimestamp(value) {
  if (!value) return "Unknown";

  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return value;
  }

  return date.toLocaleString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    hour12: true,
  });
}

function HistoryPanel({ history, loading }) {
  return (
    <section id="history" className="history-section">
      <div className="history-heading">
        <div>
          <p className="section-eyebrow">ACTIVITY</p>
          <h2>Analysis History</h2>
          <p className="history-subtitle">
            Review your recently analyzed pipeline runs.
          </p>
        </div>

        <span className="history-count">{history.length} records</span>
      </div>

      {loading ? (
        <p className="history-message">Loading analysis history...</p>
      ) : history.length === 0 ? (
        <p className="history-message">No analysis history found.</p>
      ) : (
        <div className="history-list">
          {history.slice(0, 5).map((item) => (
            <div className="history-card" key={item.id}>
              <div className="history-card-header">
                <div>
                  <h3>{item.run_name}</h3>
                  <p className="history-pipeline">{item.pipeline_name}</p>
                </div>

                <span
                  className={`history-status ${
                    item.status?.toLowerCase() === "failed"
                      ? "status-failed"
                      : item.status?.toLowerCase() === "succeeded"
                        ? "status-succeeded"
                        : ""
                  }`}
                >
                  {item.status || "Unknown"}
                </span>
              </div>

              <div className="history-details">
                <div className="history-detail">
                  <span>Pipeline ID</span>
                  <strong>{item.pipeline_id}</strong>
                </div>

                <div className="history-detail">
                  <span>Category</span>
                  <strong>{item.category || "Unknown"}</strong>
                </div>

                <div className="history-detail">
                  <span>Matched Pattern</span>
                  <strong>{item.matched_pattern || "—"}</strong>
                </div>
              </div>

              <div className="history-evidence">
                <span>Evidence</span>
                <p>{item.evidence || "No evidence available."}</p>
              </div>

              <div className="history-card-footer">
                <span>Analyzed at</span>
                <span>{formatTimestamp(item.analyzed_at)}</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}

export default HistoryPanel;
