import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

function AnalyticsComparisonCharts({ prevData, currData }) {
  // ✅ HARD SAFETY GUARD (MOST IMPORTANT)
  if (!prevData || !currData || !prevData.kpis || !currData.kpis) {
    return (
      <div
        style={{
          width: "100%",
          height: 300,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <p>Select two months to compare.</p>
      </div>
    );
  }

  // ✅ BUILD DATA ONLY AFTER GUARD
  const data = [
    {
      name: "Views",
      Previous: prevData.kpis.views ?? 0,
      Current: currData.kpis.views ?? 0,
    },
    {
      name: "Watch Time",
      Previous: prevData.kpis.watch_time ?? 0,
      Current: currData.kpis.watch_time ?? 0,
    },
    {
      name: "Subscribers",
      Previous: prevData.kpis.subscribers ?? 0,
      Current: currData.kpis.subscribers ?? 0,
    },
    {
      name: "CTR",
      Previous: prevData.kpis.ctr ?? 0,
      Current: currData.kpis.ctr ?? 0,
    },
  ];

  return (
    <div style={{ width: "100%", height: 350, marginTop: "40px" }}>
      <h3>Month Comparison</h3>

      <ResponsiveContainer>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="Previous" fill="#8884d8" />
          <Bar dataKey="Current" fill="#82ca9d" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

export default AnalyticsComparisonCharts;
