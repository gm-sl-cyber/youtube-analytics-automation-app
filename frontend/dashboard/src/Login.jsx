function LoginWithGoogle() {
  return (
    <button
      className="connect-btn"
      onClick={() =>
        (window.location.href = "http://localhost:8000/auth/login")
      }
    >
      Connect YouTube Account
    </button>
  );
}

export default LoginWithGoogle;
