function AnalysisPanel({ loading, error, analysis, onAnalyze }) {
  return (
    <>
      {loading ? (
        <section className="loading-card">
          <p className="label">PIPELINE ANALYSIS</p>
          <h2>ANALYZING...</h2>
          <p>Fetching the latest pipeline result from Azure DevOps.</p>
        </section>
      ) : error ? (
        <section className="error-card">
          <p className="label">ERROR</p>
          <h2>Unable to analyze pipeline</h2>
          <p>{error}</p>
          <button onClick={onAnalyze} disabled={loading}>
            RETRY
          </button>
        </section>
      ) : analysis?.status === "Succeeded" ? (
        <section className="success-card">
          <p className="label">PIPELINE STATUS</p>
          <h2>PIPELINE SUCCESSFUL</h2>
          <p>{analysis.message}</p>
          <button onClick={onAnalyze}>ANALYZE AGAIN</button>
        </section>
      ) : analysis?.status === "Error" ? (
        <section className="error-card">
          <p className="label">AZURE DEVOPS ERROR</p>
          <h2>UNABLE TO ANALYZE PIPELINE</h2>
          <p>{analysis.message}</p>
          <button onClick={onAnalyze}>RETRY</button>
        </section>
      ) : analysis?.status === "Not Available" ? (
        <section className="error-card">
          <p className="label">PIPELINE STATUS</p>
          <h2>NO PIPELINE RUNS FOUND</h2>
          <p>{analysis.message}</p>
          <button onClick={onAnalyze}>ANALYZE AGAIN</button>
        </section>
      ) : analysis?.status === "Not Failed" ? (
        <section className="success-card">
          <p className="label">PIPELINE STATUS</p>
          <h2>NO FAILURE TO ANALYZE</h2>
          <p>{analysis.message}</p>
        </section>
      ) : analysis?.status === "Failed" && !analysis?.analysis ? (
        <section className="error-card">
          <p className="label">ANALYSIS UNAVAILABLE</p>
          <h2>FAILURE LOG NOT FOUND</h2>
          <p>{analysis.message}</p>
        </section>
      ) : (
        <section className="pipeline-card">
          <div className="pipeline-header">
            <div>
              <p className="label">PIPELINE ANALYSIS</p>
              <h2>{analysis ? analysis.run_name : "Waiting..."}</h2>
            </div>

            <div className="failure-status">
              {analysis ? analysis.status : "WAITING"}
            </div>
          </div>

          <div className="failure-info">
            <p className="label">FAILURE CATEGORY</p>

            <h2>{analysis?.analysis?.category?.toUpperCase() || "WAITING"}</h2>

            <p>
              {analysis?.analysis?.matched_pattern || "No pattern available"}
            </p>

            {analysis?.analysis?.confidence != null && (
              <div className="confidence-info">
                <p className="label">CONFIDENCE</p>
                <strong>{analysis.analysis.confidence}</strong>
              </div>
            )}
          </div>

          {analysis?.analysis?.ambiguous && (
            <div className="ambiguity-warning">
              <p className="label">MULTIPLE CATEGORIES DETECTED</p>

              <p>
                Multiple failure categories matched this pipeline log. Review
                the evidence before confirming the root cause.
              </p>

              <div className="candidate-categories">
                {(analysis.analysis.candidate_categories || []).map(
                  (category) => (
                    <span className="category-badge" key={category}>
                      {category}
                    </span>
                  ),
                )}
              </div>
            </div>
          )}

          <div className="evidence">
            <p className="label">EVIDENCE</p>
            <p>{analysis?.analysis?.evidence || "No evidence available."}</p>
          </div>

          {analysis?.analysis?.additional_errors?.length > 0 && (
            <div className="additional-errors">
              <p className="label">ADDITIONAL ERRORS</p>

              {analysis.analysis.additional_errors.map((item, index) => (
                <div className="additional-error-item" key={index}>
                  <strong>{item.category}</strong>
                  <p>
                    {item.evidence || item.line || "No evidence available."}
                  </p>
                </div>
              ))}
            </div>
          )}

          <button onClick={onAnalyze} disabled={loading}>
            {loading ? "ANALYZING..." : "ANALYZE AGAIN"}
          </button>
        </section>
      )}
    </>
  );
}

export default AnalysisPanel;
