import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeRaw from "rehype-raw";
import LoginWithGoogle from "../Login";

function AnalyticsReport({ report, isConnected }) {
  if (!isConnected) {
    return (
      <div className="card" style={{ textAlign: "center" }}>
        <h3>Please connect your YouTube account</h3>
        <LoginWithGoogle />
      </div>
    );
  }

  const generateReport = async () => {
    // 🔥 STEP 1: Get analytics list (REAL DATA)
    const res = await fetch(
      `${import.meta.env.VITE_API_BASE}/analytics/list`,
      { credentials: "include" }
    );
    const data = await res.json();

    if (!Array.isArray(data.analytics) || data.analytics.length < 2) {
      alert("Not enough analytics data to generate a report.");
      return;
    }

    // 🔥 STEP 2: Sort months safely
    const sorted = [...data.analytics].sort((a, b) =>
      a.month.localeCompare(b.month)
    );

    const currentMonth = sorted[sorted.length - 1].month;
    const previousMonth = sorted[sorted.length - 2].month;

    // 🔥 STEP 3: Generate report (NO HARDCODE)
    await fetch(
      `${import.meta.env.VITE_API_BASE}/reports/generate?` +
        new URLSearchParams({
          currentMonth,
          previousMonth,
        }),
      {
        method: "POST",
        credentials: "include",
      }
    );

    window.location.reload();
  };

  return (
    <div className="card">
      <div className="card-title">AI Analytics Report</div>

      {report?.summary ? (
        <ReactMarkdown
          remarkPlugins={[remarkGfm]}
          rehypePlugins={[rehypeRaw]}
        >
          {report.summary}
        </ReactMarkdown>
      ) : (
        <p>No report available yet.</p>
      )}

      <button style={{ marginTop: "16px" }} onClick={generateReport}>
        Generate Report
      </button>
    </div>
  );
}

export default AnalyticsReport;
