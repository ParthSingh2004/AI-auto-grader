import { useEffect, useState } from "react"
import API from "../services/api"
import Navbar from "../components/Navbar"
import Sidebar from "../components/Sidebar"
import { PieChart, Pie, Cell, Tooltip } from "recharts"

export default function StudentDashboard() {

  const [data, setData] = useState(null)

  useEffect(() => {
    API.get("/student/results?student_id=1")
      .then(res => setData(res.data))
  }, [])

  if (!data) {
  return (
    <div className="container">

      <Sidebar role="student" />

      <div className="main">

        <Navbar title="Student Dashboard" />

        <div style={{ padding: "20px" }}>

          <div className="grid">
            {[1,2,3].map(i => (
              <div key={i} className="card skeleton skeleton-card"></div>
            ))}
          </div>

          <div className="card" style={{ marginTop: "20px" }}>
            <div className="skeleton skeleton-text"></div>
            <div className="skeleton skeleton-text"></div>
          </div>

        </div>

      </div>

    </div>
  )
}
  const pieData = data.summary.subjects.map(s => ({
    name: s.subject,
    value: s.percentage
  }))

  return (
    <div className="container">

      <Sidebar role="student" />

      <div className="main">

        <Navbar title="Student Dashboard" />

        <div className="fade-in" style={{ padding: "20px" }}>
          {/* CARDS */}
          <div className="grid">

            <div className="card">
              <p>Total Marks</p>
              <h2>{data.summary.total_marks}</h2>
            </div>

            <div className="card">
              <p>Percentage</p>
              <h2>{data.summary.percentage}%</h2>
            </div>

            <div className="card">
              <p>Subjects</p>
              <h2>{data.summary.subjects.length}</h2>
            </div>

          </div>

          {/* CHART */}
          <div className="card" style={{ marginTop: "20px" }}>
            <h3>Performance</h3>

            <PieChart width={400} height={300}>
              <Pie data={pieData} dataKey="value" outerRadius={100}>
                {pieData.map((_, i) => (
                  <Cell key={i} fill={`hsl(${i * 60}, 70%, 50%)`} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>

          </div>

        </div>

      </div>
    </div>
  )
}