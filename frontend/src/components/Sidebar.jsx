import { Link } from "react-router-dom"

export default function Sidebar({ role }) {
  return (
    <div className="sidebar">

      <h2>AI Grader</h2>

      {role === "student" && <Link to="/student">Dashboard</Link>}
      {role === "teacher" && <Link to="/teacher">Submissions</Link>}
      {role === "admin" && <Link to="/admin">Analytics</Link>}

      <Link to="/settings">Settings</Link>

    </div>
  )
}