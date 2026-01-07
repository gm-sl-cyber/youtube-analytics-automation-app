import AnalyticsCharts from "../AnalyticsCharts";
import LoginWithGoogle from "../Login";

function ViewsOverTime({ analytics, isConnected }) {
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
      <div className="card-title">Views Over Time</div>
      <AnalyticsCharts data={analytics} />
    </div>
  );
}

export default ViewsOverTime;
