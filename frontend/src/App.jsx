import { useState, useEffect, useCallback } from "react";
import Sidebar from "./components/Sidebar";
import Header from "./components/Header";
import RunCard from "./components/RunCard";
import AnalysisPanel from "./components/AnalysisPanel";
import HistoryPanel from "./components/HistoryPanel";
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

  const fetchPipelines = useCallback(async () => {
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
  }, []);

  const fetchPipelineRuns = async (pipelineId) => {
    setRunsLoading(true);
    setRunsError(null);
    setPipelineRuns([]);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/pipelines/${pipelineId}/runs`,
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          `HTTP ${response.status}: ${data.detail || JSON.stringify(data)}`,
        );
      }

      setPipelineRuns(data);
    } catch (err) {
      console.error("Pipeline runs fetch failed:", err);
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

  const fetchHistory = useCallback(async () => {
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
  }, []);

  useEffect(() => {
    Promise.resolve().then(() => {
      fetchHistory();
      fetchPipelines();
    });
  }, [fetchHistory, fetchPipelines]);

  return (
    <div className="app-shell">
      <Sidebar />

      <div className="main-content">
        <Header onRefresh={fetchPipelines} refreshing={pipelinesLoading} />

        <main id="dashboard" className="dashboard-content">
          <section id="pipelines" className="pipelines-section">
            <div className="pipelines-header">
              <h2>Available Pipelines</h2>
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
                    {pipelineRuns.map((run, index) => (
                      <RunCard
                        key={run.id}
                        run={run}
                        selected={selectedRun?.id === run.id}
                        onSelect={() => setSelectedRun(run)}
                        index={index}
                      />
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

          <AnalysisPanel
            loading={loading}
            error={error}
            analysis={analysis}
            onAnalyze={analyzePipeline}
          />

          <HistoryPanel history={history} loading={historyLoading} />
        </main>
      </div>
    </div>
  );
}

export default App;
