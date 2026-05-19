import { useEffect, useState } from "react"
import API from "../services/api"
import Navbar from "../components/Navbar"
import Sidebar from "../components/Sidebar"
import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts"

export default function AdminDashboard() {

  const [data, setData] = useState(null)

  useEffect(() => {
    API.get("/admin/class-performance")
      .then(res => setData(res.data))
  }, [])

  if (!data) {
  return (
    <div className="container">

      <Sidebar role="admin" />

      <div className="main">

        <Navbar title="Admin Dashboard" />

        <div style={{ padding: "20px" }}>

          <div className="card skeleton skeleton-card"></div>

          <div className="card" style={{ marginTop: "20px" }}>
            {[1,2,3,4].map(i => (
              <div key={i} className="skeleton skeleton-text"></div>
            ))}
          </div>

        </div>

      </div>

    </div>
  )
}
  return (
    <div className="container">

      <Sidebar role="admin" />

      <div className="main">

        <Navbar title="Admin Dashboard" />

        <div className="fade-in" style={{ padding: "20px" }}>

          {/* CLASS AVG */}
          <div className="card">
            <p>Class Average</p>
            <h2>{data.class_average}%</h2>
          </div>

          {/* CHART */}
          <div className="card" style={{ marginTop: "20px" }}>
            <h3>Performance</h3>

            <BarChart width={600} height={300} data={data.students}>
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="percentage" fill="#0ea5e9" />
            </BarChart>

          </div>

          {/* LEADERBOARD */}
          <div className="card" style={{ marginTop: "20px" }}>

            <h3>Leaderboard</h3>

            <table className="table">

              <thead>
                <tr>
                  <th>Rank</th>
                  <th>Name</th>
                  <th>Percentage</th>
                </tr>
              </thead>

              <tbody>
                {data.students.map(s => (
                  <tr key={s.student_id}>

                    <td>
                      {s.rank === 1 && "🥇"}
                      {s.rank === 2 && "🥈"}
                      {s.rank === 3 && "🥉"}
                      {s.rank}
                    </td>

                    <td>{s.name}</td>
                    <td>{s.percentage}%</td>

                  </tr>
                ))}
              </tbody>

            </table>

          </div>

        </div>

      </div>
    </div>
  )
}