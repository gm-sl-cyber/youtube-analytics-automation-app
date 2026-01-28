function LoginWithGoogle() {
  return (
    <button
      className="connect-btn"
      onClick={() =>
        (window.location.href = `${import.meta.env.VITE_API_BASE}/auth/login`)
      }
    >
      Connect YouTube Account
    </button>
  );
}

export default LoginWithGoogle;
