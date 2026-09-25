import './App.css'

function App() {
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
    <section className='pipeline-card'>
      <div className='pipeline-header'>
        <div>
          <p className='label'>LATEST PIPELINE</p>
          <h2>20260924.2</h2>
        </div>

        <div className='failure-status'>
          FAILED
        </div>
      </div>

      <div className='failure-info'>
        <p className='label'>FAILURE CATEGORY</p>
        <h2>NETWORK FAILURE</h2>
        <p>connection timed out</p>
      </div>

      <div className='evidence'>
        <p className='label'>EVIDENCE</p>
        <p>
          ERROR: Connection timed out while connecting to the database.
        </p>
      </div>

      <button>ANALYZE AGAIN</button>
    </section>

    <section className='analysis'>
      <p className='label'>ANALYSIS</p>

      <div className='analysis-grid'>
        <div className='analysis-card'>
          <p className='label'>CATEGORY</p>
          <h3>NETWORK</h3>
        </div>

        <div className='analysis-card'>
          <p className='label'>RUN</p>
          <h3>#5</h3>
        </div>

        <div className='analysis-card'>
          <p className='label'>MATCHED PATTERN</p>
          <h3>connection timed out</h3>
        </div>
      </div>
    </section>
  </main>
</div>
  )
}

export default App
