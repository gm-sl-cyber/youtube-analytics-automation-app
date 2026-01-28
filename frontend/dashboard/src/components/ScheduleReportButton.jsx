import { useEffect, useState } from "react";

function ScheduleReportButton({ userEmail }) {
  const [scheduled, setScheduled] = useState(false);
  const [loading, setLoading] = useState(false);

  // 🔁 Load real status from backend
  useEffect(() => {
    fetch(`${import.meta.env.VITE_API_BASE}/reports/schedule-status`, {
      credentials: "include",
    })
      .then(res => res.json())
      .then(data => {
        setScheduled(data.scheduled);
      });
  }, []);

  const handleSchedule = async () => {
    setLoading(true);

    const res = await fetch(`${import.meta.env.VITE_API_BASE}/reports/schedule`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify({
        email: userEmail,
        frequency: "10min", // can be changed later
      }),
    });

    if (res.ok) {
      setScheduled(true);
    }

    setLoading(false);
  };

  const handleUnschedule = async () => {
    setLoading(true);

    const res = await fetch(`${import.meta.env.VITE_API_BASE}/reports/unschedule`, {
      method: "POST",
      credentials: "include",
    });

    if (res.ok) {
      setScheduled(false);
    }

    setLoading(false);
  };

  return (
    <button
      onClick={scheduled ? handleUnschedule : handleSchedule}
      disabled={loading}
      style={{
        position: "fixed",
        bottom: "24px",
        right: "24px",
        padding: "12px 18px",
        backgroundColor: scheduled ? "#444" : "#e60000",
        color: "white",
        border: "none",
        borderRadius: "24px",
        cursor: "pointer",
        fontWeight: "600",
      }}
    >
      {loading
        ? "Please wait..."
        : scheduled
        ? "Unschedule Report"
        : "Schedule Report"}
    </button>
  );
}

export default ScheduleReportButton;
