import { useState } from 'react'
import './App.css'

function App() {
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

const analyzePipeline = async () => {
  setLoading(true)
  setError(null)


  try {
    const response = await fetch('http://127.0.0.1:8000/analyze')

    const data = await response.json()

    setAnalysis(data)
  }  catch (err) {
    setError(err.message)
  }  finally {
    setLoading(false)
  }
}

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
</main>
</div>
  )
}

export default App
