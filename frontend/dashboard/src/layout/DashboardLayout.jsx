import { NavLink, Outlet } from "react-router-dom";
import Header from "./Header";
import ScheduleReportButton from "../components/ScheduleReportButton";


function DashboardLayout({ isConnected, userEmail }) {
  return (
    <>
      <Header isConnected={isConnected} userEmail={userEmail} />

      <div className="dashboard-container">
        <h2 className="dashboard-title">YouTube Analytics Dashboard</h2>

       <div
  style={{
    display: "flex",
    gap: "16px",
    marginBottom: "24px",
    justifyContent: "center",
    width: "100%",
  }}
>

  <NavLink to="/" end className="nav-tab">
    Views Over Time
  </NavLink>
  <NavLink to="/table" className="nav-tab">
    Analytics Table
  </NavLink>
  <NavLink to="/comparison" className="nav-tab">
    Month Comparison
  </NavLink>
  <NavLink to="/report" className="nav-tab">
    Analytics Report
  </NavLink>
</div>


        <Outlet />
        {/* FLOATING SCHEDULER BUTTON */}
      {isConnected && (
        <ScheduleReportButton userEmail={userEmail} />
      )}

      </div>
      

    </>
    
  );
}

export default DashboardLayout;
