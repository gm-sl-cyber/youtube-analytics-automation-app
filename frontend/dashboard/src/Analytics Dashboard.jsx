import { useEffect, useState } from "react";
import AnalyticsCharts from "./AnalyticsCharts";
import LoginWithGoogle from "./Login.jsx";
import ReactMarkdown from "react-markdown";
import AnalyticsComparisonCharts from "./AnalyticsComparisonCharts";

function AnalyticsDashboard() {
  const [analytics, setAnalytics] = useState([]);
  const [selectedMonth, setSelectedMonth] = useState("");

  const [prevMonth, setPrevMonth] = useState("");
  const [currMonth, setCurrMonth] = useState("");

  const [prevData, setPrevData] = useState(null);
  const [currData, setCurrData] = useState(null);

  const [report, setReport] = useState(null);

  // ===============================
  // Fetch analytics data
  // ===============================
  useEffect(() => {
    fetch(`${import.meta.env.VITE_API_BASE}/analytics/list`, {credentials: "include"})
      .then((res) => res.json())
      .then((data) => {
        console.log("API Response:", data);
        setAnalytics(data.analytics);
      })
      .catch((err) => console.error("Fetch error:", err));
  }, []);

  // ===============================
  // Fetch latest AI report
  // ===============================
  useEffect(() => {
    fetch(`${import.meta.env.VITE_API_BASE}/reports/latest`, {credentials: "include"})
      .then(res => res.json())
      .then(data => {
        console.log("Report API response:", data);
        setReport(data);
      })
      .catch(err => console.error("Report fetch error:", err));
  }, []);

  // ===============================
  // DEFAULT comparison (latest vs previous)
  // ===============================
  useEffect(() => {
    if (analytics.length < 2) return;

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

  // ===============================
  // Manual Generate button handler
  // ===============================
  const handleGenerateComparison = () => {
    if (!prevMonth || !currMonth) {
      alert("Please select both months");
      return;
    }

    const prev = analytics.find(a => a.month === prevMonth);
    const curr = analytics.find(a => a.month === currMonth);

    setPrevData(prev);
    setCurrData(curr);
  };

  return (
    <div className="dashboard-container">
      <LoginWithGoogle />
      <h2 className="dashboard-title">YouTube Analytics Dashboard</h2>

      

      {/* Analytics table */}
      {analytics.length === 0 ? (
        <p>No analytics data available</p>
      ) : (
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
            {analytics.map((item, index) => (
              <tr key={index}>
                <td>{item.month}</td>
                <td>{item.kpis.views}</td>
                <td>{item.kpis.watch_time}</td>
                <td>{item.kpis.subscribers}</td>
                <td>{item.kpis.ctr}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

     <div className="card">
  <div className="card-title">Monthly Trends</div>
  <AnalyticsCharts data={analytics} />
</div>


{/* Month selection */}
      <div className="card">
  <div className="card-title">Month Comparison</div>

  <div className="controls">

        <label>Previous Month: </label>
        <select value={prevMonth} onChange={(e) => setPrevMonth(e.target.value)}>
          <option value="">Select</option>
          {analytics.map(a => (
            <option key={a.month} value={a.month}>{a.month}</option>
          ))}
        </select>

        <label style={{ marginLeft: "20px" }}>Current Month: </label>
        <select value={currMonth} onChange={(e) => setCurrMonth(e.target.value)}>
          <option value="">Select</option>
          {analytics.map(a => (
            <option key={a.month} value={a.month}>{a.month}</option>
          ))}
        </select>

        <button
          style={{ marginLeft: "20px", padding: "4px 12px" }}
          onClick={handleGenerateComparison}
        >
          Generate
        </button>
      </div>
      </div>

      <div className="card">
  <div className="card-title">Month Comparison Overview</div>
  <AnalyticsComparisonCharts
    prevData={prevData}
    currData={currData}
  />
</div>


      {report?.summary && (
  <div className="card">
    <div className="card-title">AI Monthly Insights</div>
    <ReactMarkdown>{report.summary}</ReactMarkdown>
  </div>
)}
    </div>
  );
}

export default AnalyticsDashboard;
