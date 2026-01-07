import LoginWithGoogle from "../Login";

function AnalyticsTable({ analytics, isConnected }) {
  // ✅ SAFETY GUARD
  if (!Array.isArray(analytics) || analytics.length === 0) {
    return (
      <div style={{ padding: "20px", textAlign: "center" }}>
        <p>No analytics data available yet.</p>
      </div>
    );
  }
   if (!isConnected) {
    return (
      <div className="card" style={{ textAlign: "center" }}>
        <h3>Please connect your YouTube account</h3>
        <LoginWithGoogle />
      </div>
    );
  }

  return (
    <div className="card">
      <div className="card-title">Analytics Table</div>
      <table className="analytics-table">
        <thead>
          <tr>
            <th>Month</th>
            <th>Views</th>
            <th>Watch Time</th>
            <th>Subscribers</th>
            <th>CTR</th>
          </tr>
        </thead>
        <tbody>
          {analytics.map((a, i) => (
            <tr key={i}>
              <td>{a.month}</td>
              <td>{a.kpis.views}</td>
              <td>{a.kpis.watch_time}</td>
              <td>{a.kpis.subscribers}</td>
              <td>{a.kpis.ctr}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default AnalyticsTable;
