import LoginWithGoogle from "../Login";

function Header({ isConnected, userEmail }) {
  return (
    <div
      style={{
        width: "100%",
        backgroundColor: "#e60000",
        padding: "12px 24px",
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        boxSizing: "border-box",
      }}
    >
      {/* Left side logo/title */}
      <div style={{ color: "white", fontSize: "20px", fontWeight: "600" }}>
        ▶ YouTube Analytics
      </div>

      {/* Right side auth state */}
      {isConnected ? (
        <div style={{ display: "flex", gap: "10px", alignItems: "center" }}>
          <div
            className="connect-btn"
          >
            Connected: {userEmail}
          </div>

          <button
            className="connect-btn"
            onClick={() => {
              fetch(`${import.meta.env.VITE_API_BASE}/auth/logout`, {
                method: "POST",
                credentials: "include",
              }).then(() => window.location.reload());
            }}
          >
            Logout
          </button>
        </div>
      ) : (
        <LoginWithGoogle />
      )}
    </div>
  );
}

export default Header;
