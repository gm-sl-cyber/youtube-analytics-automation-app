import { useEffect, useState } from "react";
import AnalyticsComparisonCharts from "../AnalyticsComparisonCharts";
import LoginWithGoogle from "../Login";

function MonthComparison({ analytics, isConnected }) {
  // ✅ SAFETY GUARD
  if (!Array.isArray(analytics) || analytics.length === 0) {
    return (
      <div style={{ padding: "20px", textAlign: "center" }}>
        <p>No analytics data available yet.</p>
      </div>
    );
  }
  
  const [prevMonth, setPrevMonth] = useState("");
  const [currMonth, setCurrMonth] = useState("");
  const [prevData, setPrevData] = useState(null);
  const [currData, setCurrData] = useState(null);

  // Default: latest vs previous
  useEffect(() => {
    if (!analytics || analytics.length < 2) return;

    const sorted = [...analytics].sort((a, b) =>
      a.month.localeCompare(b.month)
    );

    const latest = sorted[sorted.length - 1];
    const previous = sorted[sorted.length - 2];

    setPrevMonth(previous.month);
    setCurrMonth(latest.month);
    setPrevData(previous);
    setCurrData(latest);
  }, [analytics]);

  const handleGenerate = () => {
    const prev = analytics.find(a => a.month === prevMonth);
    const curr = analytics.find(a => a.month === currMonth);

    setPrevData(prev);
    setCurrData(curr);
  };

  if (!isConnected) {
    return (
      <div className="card" style={{ textAlign: "center" }}>
        <h3>Please connect your YouTube account</h3>
        <LoginWithGoogle />
      </div>
    );
  }

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "24px" }}>
    <div>
      {/* Month selection */}
      <div className="card">
        <div className="card-title">Month Comparison</div>

        <div className="controls">
          <label>Previous Month:</label>
          <select
            value={prevMonth}
            onChange={(e) => setPrevMonth(e.target.value)}
          >
            <option value="">Select</option>
            {analytics.map(a => (
              <option key={a.month} value={a.month}>
                {a.month}
              </option>
            ))}
          </select>

          <label style={{ marginLeft: "20px" }}>Current Month:</label>
          <select
            value={currMonth}
            onChange={(e) => setCurrMonth(e.target.value)}
          >
            <option value="">Select</option>
            {analytics.map(a => (
              <option key={a.month} value={a.month}>
                {a.month}
              </option>
            ))}
          </select>

          <button onClick={handleGenerate}>Generate</button>
        </div>
      </div>

      {/* Comparison chart */}
      <div className="card">
        <div className="card-title">Month Comparison Overview</div>
        <AnalyticsComparisonCharts
          prevData={prevData}
          currData={currData}
        />
      </div>
    </div>
    </div>
  );
}

export default MonthComparison;
