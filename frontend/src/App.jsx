
import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [history, setHistory] = useState([])
  const [historyLoading, setHistoryLoading] = useState(true)

  const analyzePipeline = async () => {
    setLoading(true)
    setError(null)
    setHistoryLoading(true)

    try {
      const response = await fetch('http://127.0.0.1:8000/analyze')

      if (!response.ok) {
        throw new Error(`Analysis request failed with status ${response.status}`)
      }

      const data = await response.json()

      setAnalysis(data)
      await fetchHistory()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const fetchHistory = async () => {
    setHistoryLoading(true)

    try {
      const response = await fetch('http://127.0.0.1:8000/history')

      if (!response.ok) {
        throw new Error('Unable to fetch analysis history.')
      }

      const data = await response.json()
      setHistory(data)
    } catch (err) {
      console.error("Unable to fetch history:", err)
    } finally {
      setHistoryLoading(false)
    }
  }

  useEffect(() => {
    fetchHistory()
  }, [])

  return (
    <div className='app'>
      <header className='header'>
        <div>
          <h1>Pipeline Failure Analyzer</h1>
          <p>Azure DevOps pipeline analysis</p>
        </div>

        <div className='status'>
          ● ONLINE
        </div>
      </header>

      <main>
        {loading ? (
          <section className='loading-card'>
            <p className='label'>PIPELINE ANALYSIS</p>
            <h2>ANALYZING...</h2>
            <p>Fetching the latest pipeline result from Azure DevOps.</p>
          </section>
        ) : error ? (
          <section className='error-card'>
            <p className='label'>ERROR</p>
            <h2>Unable to analyze pipeline</h2>
            <p>{error}</p>
            <button onClick={analyzePipeline} disabled={loading}>
              RETRY
            </button>
          </section>
        ) : analysis?.status === 'Succeeded' ? (
          <section className='success-card'>
            <p className='label'>PIPELINE STATUS</p>
            <h2>PIPELINE SUCCESSFUL</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>
              ANALYZE AGAIN
            </button>
          </section>
        ) : analysis?.status === 'Error' ? (
          <section className='error-card'>
            <p className='label'>AZURE DEVOPS ERROR</p>
            <h2>UNABLE TO ANALYZE PIPELINE</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>
              RETRY
            </button>
          </section>
        ) : analysis?.status === 'Not Available' ? (
          <section className='error-card'>
            <p className='label'>PIPELINE STATUS</p>
            <h2>NO PIPELINE RUNS FOUND</h2>
            <p>{analysis.message}</p>

            <button onClick={analyzePipeline}>
              ANALYZE AGAIN
            </button>
          </section>
        ) : (
          <section className='pipeline-card'>
            <div className='pipeline-header'>
              <div>
                <p className='label'>LATEST PIPELINE</p>
                <h2>{analysis ? analysis.run_name : 'Waiting...'}</h2>
              </div>

              <div className='failure-status'>
                {analysis ? analysis.status : 'WAITING'}
              </div>
            </div>

            <div className='failure-info'>
              <p className='label'>FAILURE CATEGORY</p>
              <h2>
                {analysis ? analysis.analysis.category.toUpperCase() : 'WAITING'}
              </h2>
              <p>
                {analysis ? analysis.analysis.matched_pattern : 'Waiting...'}
              </p>
            </div>

            <div className='evidence'>
              <p className='label'>EVIDENCE</p>
              <p>
                {analysis ? analysis.analysis.evidence : 'Waiting for analysis...'}
              </p>
            </div>

            <button onClick={analyzePipeline} disabled={loading}>
              {loading ? 'ANALYZING...' : 'ANALYZE AGAIN'}
            </button>
          </section>
        )}

        <section className='history-section'>
          <h2>Analysis History</h2>
          {historyLoading ? (
            <p>Loading analysis history...</p>
          ) : history.length === 0 ? (
            <p>No analysis history found.</p>
          ) : (
            history.slice(0, 5).map((item) => (
              <div className='history-card' key={item.id}>
                <h3>{item.run_name}</h3>
                <p>Status: {item.status}</p>
                <p>Category: {item.category}</p>
                <p>Pattern: {item.matched_pattern}</p>
                <p>Evidence: {item.evidence}</p>
                <p>Analyzed at: {item.analyzed_at}</p>
              </div>
            ))
          )}
        </section>
      </main>
    </div>
  )
}

export default App
