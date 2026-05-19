import { useNavigate } from "react-router-dom"
import "../styles/global.css"

export default function Home() {

  const navigate = useNavigate()

  return (
    <div style={containerStyle}>

      {/* HEADER */}
      <div style={headerStyle}>
        <h1>AI Auto Grader</h1>
        <p>Automated Answer Evaluation System</p>
      </div>

      {/* LOGIN CARDS */}
      <div style={cardContainer}>

        <div style={card} onClick={() => navigate("/login/student")}>
          <h2>Student</h2>
          <p>View results, performance & feedback</p>
        </div>

        <div style={card} onClick={() => navigate("/login/teacher")}>
          <h2>Teacher</h2>
          <p>Review submissions & approve marks</p>
        </div>

        <div style={card} onClick={() => navigate("/login/admin")}>
          <h2>Admin</h2>
          <p>Manage system, classes & analytics</p>
        </div>

      </div>

    </div>
  )
}

/* ---------------- STYLES ---------------- */

const containerStyle = {
  height: "100vh",
  background: "linear-gradient(135deg, #0ea5e9, #0369a1)",
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  justifyContent: "center",
  color: "white"
}

const headerStyle = {
  textAlign: "center",
  marginBottom: "40px"
}

const cardContainer = {
  display: "flex",
  gap: "30px"
}

const card = {
  background: "white",
  color: "#0f172a",
  padding: "30px",
  borderRadius: "12px",
  width: "250px",
  cursor: "pointer",
  textAlign: "center",
  boxShadow: "0 10px 30px rgba(0,0,0,0.2)",
  transition: "0.3s"
}