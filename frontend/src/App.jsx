import './App.css'

function App() {
  return (
    <div className='app'>
      <header>
        <h1>Pipeline Failure Analyzer</h1>
        <p>Azure DevOps pipeline analysis</p>
      </header>
      <main>
        <section className="pipeline-card">
          <h2>Latest Pipeline</h2>
          <p>Waiting for analysis...</p>
        </section>
      </main>
    </div>
  )
}

export default App
