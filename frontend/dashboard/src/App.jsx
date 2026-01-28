import { BrowserRouter, Routes, Route } from "react-router-dom";
import DashboardLayout from "./layout/DashboardLayout";
import ViewsOverTime from "./pages/ViewsOverTime";
import AnalyticsTable from "./pages/AnalyticsTable";
import MonthComparison from "./pages/MonthComparison";
import AnalyticsReport from "./pages/AnalyticsReport";
import { useEffect, useState } from "react";

function App() {
  const [analytics, setAnalytics] = useState([]);
  const [report, setReport] = useState(null);

  // const isConnected = true; // later from backend
  // const userEmail = "owner@gmail.com"; // later from Google OAuth

  const [isConnected, setIsConnected] = useState(false);
const [userEmail, setUserEmail] = useState(null);

useEffect(() => {
  fetch(`${import.meta.env.VITE_API_BASE}/auth/status`, {
    credentials: "include",
  })
    .then(res => res.json())
    .then(data => {
      setIsConnected(data.connected);
      setUserEmail(data.email);
    });
}, []);

  useEffect(() => {
    fetch(`${import.meta.env.VITE_API_BASE}/analytics/list`, {credentials: "include"})
      .then(res => res.json())
      .then(data => {
        console.log("API Response:", data);
        setAnalytics(data.analytics);
      });
  }, []);

  useEffect(() => {
    fetch(`${import.meta.env.VITE_API_BASE}/reports/latest`, {credentials: "include"})
      .then(res => res.json())
      .then(data => setReport(data));
  }, []);

  return (
    <BrowserRouter>
      <Routes>
        <Route
          element={<DashboardLayout isConnected={isConnected} userEmail={userEmail} />}
        >
          <Route index element={<ViewsOverTime analytics={analytics} isConnected={isConnected} />} />
          <Route path="table" element={<AnalyticsTable analytics={analytics} isConnected={isConnected} />} />
          <Route path="comparison" element={<MonthComparison analytics={analytics} isConnected={isConnected} />} />
          <Route path="report" element={<AnalyticsReport report={report} isConnected={isConnected} />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
