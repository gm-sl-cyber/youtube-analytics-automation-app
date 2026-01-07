import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";


function AnalyticsCharts({ data }) {
  // ✅ SAFETY GUARD
  if (!Array.isArray(data) || data.length === 0) {
    return (
      <div style={{ width: "100%", height: 300, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <p>No analytics data available yet.</p>
      </div>
    );
  }
  
  const formattedData = data.map(item => ({
  month: item.month,
  views: item.kpis?.views ?? 0,
  watchTime: item.kpis?.watch_time ?? 0,
  subscribers: item.kpis?.subscribers ?? 0,
  ctr: item.kpis?.ctr ?? 0,
}));

  return (
    <div style={{ width: "100%", height: 300 }}>
      <h3>Views Over Time</h3>
      <ResponsiveContainer>
        <LineChart data={formattedData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="month" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="views" stroke="#8884d8" />
          <Line type="monotone" dataKey="watchTime" stroke="#82ca9d" />
          <Line type="monotone" dataKey="subscribers" stroke="#ffc658" />
          <Line type="monotone" dataKey="ctr" stroke="#ff7300" />
          <Line type="monotone" dataKey="impressions" stroke="#0088FE" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

export default AnalyticsCharts;
