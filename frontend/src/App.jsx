import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(true);
  const [pipelines, setPipelines] = useState([]);
  const [pipelinesLoading, setPipelinesLoading] = useState(true);
  const [pipelinesError, setPipelinesError] = useState(null);
  const [selectedPipeline, setSelectedPipeline] = useState(null);
  const [pipelineRuns, setPipelineRuns] = useState([]);
  const [runsLoading, setRunsLoading] = useState(false);
  const [runsError, setRunsError] = useState(null);
  const [selectedRun, setSelectedRun] = useState(null);

  const fetchPipelines = async () => {
    setPipelinesLoading(true);
    setPipelinesError(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/pipelines");

      if (!response.ok) {
        throw new Error("Unable to fetch pipelines.");
      }

      const data = await response.json();
      setPipelines(data);
    } catch (err) {
      setPipelinesError(err.message);
    } finally {
      setPipelinesLoading(false);
    }
  };

  const fetchPipelineRuns = async (pipelineId) => {
    setRunsLoading(true);
    setRunsError(null);
    setPipelineRuns([]);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/pipelines/${pipelineId}/runs`,
      );

      if (!response.ok) {
        throw new Error("Unable to fetch pipeline runs.");
      }

      const data = await response.json();
      setPipelineRuns(data);
    } catch (err) {
      setRunsError(err.message);
    } finally {
      setRunsLoading(false);
    }
  };

  const analyzePipeline = async () => {
    setLoading(true);
    setError(null);
    setHistoryLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/analyze");

      if (!response.ok) {
        throw new Error(
          `Analysis request failed with status ${response.status}`,
        );
      }

      const data = await response.json();

      setAnalysis(data);
      await fetchHistory();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const analyzeSelectedRun = async () => {
    if (!selectedPipeline || !selectedRun) {
      return;
    }

    setLoading(true);
    setError(null);
    setAnalysis(null);
    setHistoryLoading(true);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/analyze/${selectedPipeline.pipeline_id}/${selectedRun.id}`,
      );

      if (!response.ok) {
        throw new Error(
          `Analysis request failed with status ${response.status}`,
        );
      }

      const data = await response.json();

      setAnalysis(data);
      await fetchHistory();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const fetchHistory = async () => {
    setHistoryLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/history");

      if (!response.ok) {
        throw new Error("Unable to fetch analysis history.");
      }

      const data = await response.json();
      setHistory(data);
    } catch (err) {
      console.error("Unable to fetch history:", err);
    } finally {
      setHistoryLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
    fetchPipelines();
  }, []);

  return (
    <div className="app">
      <header className="header">
        <div>
          <h1>Pipeline Failure Analyzer</h1>
          <p>Azure DevOps pipeline analysis</p>
        </div>

        <div className="status">● ONLINE</div>
      </header>

      <main>
        <section className="pipelines-section">
          <div className="pipelines-header">
            <h2>Available Pipelines</h2>

            <button
              onClick={fetchPipelines}
              disabled={pipelinesLoading}
              className="refresh-button"
            >
              {pipelinesLoading ? "REFRESHING..." : "REFRESH"}
            </button>
          </div>

          {pipelinesLoading ? (
            <p>Loading pipelines...</p>
          ) : pipelinesError ? (
            <p>{pipelinesError}</p>
          ) : pipelines.length === 0 ? (
            <p>No pipelines found.</p>
          ) : (
            <div className="pipelines-grid">
              {pipelines.map((pipeline) => {
                const run = pipeline.latest_run;

                const result = (
                  run?.result ||
                  run?.status ||
                  "unknown"
                ).toLowerCase();

                const resultClass =
                  result === "failed"
                    ? "failed"
                    : result === "succeeded"
                      ? "succeeded"
                      : result === "inprogress"
                        ? "in-progress"
                        : "unknown";

                return (
                  <div
                    className={`pipeline-overview-card ${
                      selectedPipeline?.pipeline_id === pipeline.pipeline_id
                        ? "selected"
                        : ""
                    }`}
                    key={pipeline.pipeline_id}
                    onClick={() => {
                      setSelectedPipeline(pipeline);
                      setSelectedRun(null);
                      setAnalysis(null);
                      setError(null);
                      fetchPipelineRuns(pipeline.pipeline_id);
                    }}
                  >
                    <div className="pipeline-overview-header">
                      <h3>{pipeline.pipeline_name}</h3>
                      <span className={`pipeline-result ${resultClass}`}>
                        {run?.result || run?.status || "Unknown"}
                      </span>
                    </div>

                    <p className="pipeline-id">
                      Pipeline ID: {pipeline.pipeline_id}
                    </p>

                    {run ? (
                      <div className="pipeline-run-info">
                        <p>
                          <span>Latest Run</span>
                          <strong>{run.run_name}</strong>
                        </p>

                        <p>
                          <span>Execution Status</span>
                          <strong>{run.status}</strong>
                        </p>

                        <p>
                          <span>Result</span>
                          <strong>{run.result || "Not available"}</strong>
                        </p>
                      </div>
                    ) : (
                      <p>No runs available.</p>
                    )}
                  </div>
                );
              })}
            </div>
          )}
        </section>
        {selectedPipeline && (
          <section className="runs-section">
            <h2>Runs — {selectedPipeline.pipeline_name}</h2>

            {runsLoading ? (
              <p>Loading pipeline runs...</p>
            ) : runsError ? (
              <p>{runsError}</p>
            ) : pipelineRuns.length === 0 ? (
              <p>No runs found for this pipeline.</p>
            ) : (
              <>
                <div className="runs-grid">
                  {pipelineRuns.map((run) => (
                    <div
                      className={`run-card ${
                        selectedRun?.id === run.id ? "selected" : ""
                      }`}
                      key={run.id}
                      onClick={() => setSelectedRun(run)}
                    >
                      <h3>{run.name}</h3>
                      <p>Run ID: {run.id}</p>
                      <p>State: {run.state}</p>
                      <p>Result: {run.result || "Not available"}</p>
                    </div>
                  ))}
                </div>

                <button
                  className="analyze-selected-button"
                  onClick={analyzeSelectedRun}
                  disabled={!selectedRun || loading}
                >
                  {loading ? "ANALYZING..." : "ANALYZE SELECTED RUN"}
                </button>
              </>
            )}
          </section>
        )}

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
            <button onClick={analyzePipeline} disabled={loading}>
              RETRY
            </button>
          </section>
        ) : analysis?.status === "Succeeded" ? (
          <section className="success-card">
            <p className="label">PIPELINE STATUS</p>
            <h2>PIPELINE SUCCESSFUL</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>ANALYZE AGAIN</button>
          </section>
        ) : analysis?.status === "Error" ? (
          <section className="error-card">
            <p className="label">AZURE DEVOPS ERROR</p>
            <h2>UNABLE TO ANALYZE PIPELINE</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>RETRY</button>
          </section>
        ) : analysis?.status === "Not Available" ? (
          <section className="error-card">
            <p className="label">PIPELINE STATUS</p>
            <h2>NO PIPELINE RUNS FOUND</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>ANALYZE AGAIN</button>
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

              <h2>
                {analysis?.analysis?.category?.toUpperCase() || "WAITING"}
              </h2>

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

            <button onClick={analyzePipeline} disabled={loading}>
              {loading ? "ANALYZING..." : "ANALYZE AGAIN"}
            </button>
          </section>
        )}

        <section className="history-section">
          <h2>Analysis History</h2>

          {historyLoading ? (
            <p>Loading analysis history...</p>
          ) : history.length === 0 ? (
            <p>No analysis history found.</p>
          ) : (
            history.slice(0, 5).map((item) => (
              <div className="history-card" key={item.id}>
                <h3>{item.run_name}</h3>
                <p>Pipeline: {item.pipeline_name}</p>
                <p>Pipeline ID: {item.pipeline_id}</p>
                <p>Status: {item.status}</p>
                <p>Category: {item.category}</p>
                <p>Pattern: {item.matched_pattern}</p>
                <p className="history-evidence">Evidence: {item.evidence}</p>
                <p>Analyzed at: {item.analyzed_at}</p>
              </div>
            ))
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
