import { useState, useEffect } from 'react';
import './App.css';

interface POI {
  id: string;
  name: string;
  type: string;
  wait_time_mins: number;
  status: string;
  recommendation?: string;
}

import { VenueAssistant } from './components/VenueAssistant';

function App() {
  // ... existing state ...
  const [pois, setPois] = useState<POI[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchStatus = async () => {
    try {
      setLoading(true);
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/pois`);
      if (!response.ok) throw new Error('Failed to fetch venue status');
      const data = await response.json();
      setPois(data);
      setError(null);
    } catch (err) {
      setError('Could not connect to live updates. Is the backend running?');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStatus();
    // Simulate real-time updates every 30 seconds
    const interval = setInterval(fetchStatus, 30000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="app-container">
      {/* Header Navigation */}
      <header className="header" role="banner">
        <div className="brand" aria-label="Smart Venue Experience Platform">
          VenueX
        </div>
        <nav aria-label="Main Navigation">
          <button className="primary-button" aria-label="View Map">
            Live Map
          </button>
        </nav>
      </header>

      {/* Main Content Area */}
      <main role="main">
        <section className="hero-section" aria-labelledby="hero-heading">
          <h1 id="hero-heading" className="hero-title">Experience the Game, Not the Wait.</h1>
          <p className="hero-subtitle">
            Navigate the stadium, check live wait times for restrooms and food, and receive real-time updates seamlessly.
          </p>
          <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center' }}>
            <button className="primary-button" onClick={fetchStatus} disabled={loading}>
              {loading ? 'Updating...' : 'Refresh Status'}
            </button>
          </div>
        </section>

        {/* Dashboard Preview Matrix */}
        <section aria-label="Live Wait Times Preview">
          {error && (
            <div className="glass-panel" style={{ padding: '1rem', textAlign: 'center', marginBottom: '1.5rem', color: 'var(--status-danger)', border: '1px solid var(--status-danger)' }}>
              {error}
            </div>
          )}

          <div className="dashboard-grid">
            {pois.map((poi) => (
              <div key={poi.id} className="card glass-panel" aria-live="polite">
                <div className="card-header">
                  <h3 className="card-title">{poi.name}</h3>
                  <span className={`status-badge status-${poi.status}`}>
                    {poi.status}
                  </span>
                </div>
                <div className="card-content">
                  <div style={{ color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>
                    Estimated Wait: <strong style={{ color: 'var(--text-primary)' }}>{poi.wait_time_mins} mins</strong>
                  </div>
                  {poi.recommendation && (
                    <div style={{ fontSize: '0.85rem', padding: '0.5rem', borderRadius: '8px', background: 'rgba(255,255,255,0.05)', color: 'var(--accent-primary)' }}>
                      💡 {poi.recommendation}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {loading && pois.length === 0 && (
              <div style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '3rem' }}>
                <div className="loader"></div>
                <p style={{ marginTop: '1rem', color: 'var(--text-secondary)' }}>Syncing with venue sensors...</p>
              </div>
            )}
          </div>
        </section>
      </main>

      {/* Floating AI Assistant */}
      <VenueAssistant />
    </div>
  );
}

export default App;
