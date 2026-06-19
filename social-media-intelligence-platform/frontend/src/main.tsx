import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import './styles.css';

type Summary = {
  total_posts: number;
  sentiment_counts: Record<string, number>;
  top_keywords: [string, number][];
  platform_counts: Record<string, number>;
  business_insight: string;
};

function App() {
  const [summary, setSummary] = useState<Summary | null>(null);

  async function loadSummary() {
    const response = await fetch('http://localhost:8020/api/analytics/summary');
    setSummary(await response.json());
  }

  useEffect(() => { loadSummary().catch(() => null); }, []);

  return (
    <main className="container">
      <section className="hero">
        <h1>Social Media Intelligence</h1>
        <p>Streaming sentiment, trend detection, and business intelligence dashboard.</p>
      </section>

      {!summary && <div className="card">Start the FastAPI service to load analytics.</div>}
      {summary && (
        <section className="grid">
          <Metric title="Total Posts" value={summary.total_posts} />
          <Metric title="Positive" value={summary.sentiment_counts.positive || 0} />
          <Metric title="Negative" value={summary.sentiment_counts.negative || 0} />
          <div className="card wide"><h2>Business Insight</h2><p>{summary.business_insight}</p></div>
          <div className="card wide"><h2>Top Keywords</h2><ul>{summary.top_keywords.map(([k, v]) => <li key={k}>{k}: {v}</li>)}</ul></div>
        </section>
      )}
    </main>
  );
}

function Metric({ title, value }: { title: string; value: string | number }) {
  return <div className="card"><span>{title}</span><strong>{value}</strong></div>;
}

createRoot(document.getElementById('root')!).render(<App />);
