import { useEffect, useState } from "react"
import API from "../services/api"
import Navbar from "../components/Navbar"
import Sidebar from "../components/Sidebar"
import MarksModal from "../components/MarksModal"

export default function TeacherDashboard() {

  const [submissions, setSubmissions] = useState([])
  const [modalOpen, setModalOpen] = useState(false)
  const [selected, setSelected] = useState({})

  useEffect(() => {
    API.get("/teacher/submissions")
      .then(res => setSubmissions(res.data.data))
  }, [])

  const approve = async (id) => {
    await API.post(`/teacher/approve?submission_id=${id}`)
    alert("Approved")
    window.location.reload()
  }

  const openModal = (submission_id, question) => {
    setSelected({ submission_id, question })
    setModalOpen(true)
  }
  if (submissions.length === 0) {
  return (
    <div className="container">

      <Sidebar role="teacher" />

      <div className="main">

        <Navbar title="Teacher Dashboard" />

        <div className="fade-in" style={{ padding: "20px" }}>

          {[1,2].map(i => (
            <div key={i} className="card">

              <div className="skeleton skeleton-text"></div>

              {[1,2,3].map(j => (
                <div key={j} className="skeleton skeleton-table-row"></div>
              ))}

            </div>
          ))}

        </div>

      </div>

    </div>
  )
}
  return (
    <div className="container">

      <Sidebar role="teacher" />

      <div className="main">

        <Navbar title="Teacher Dashboard" />

        <div style={{ padding: "20px" }}>

          {submissions.map(sub => (

            <div key={sub.submission_id} className="card" style={{ marginBottom: "20px" }}>

              <div style={{ display: "flex", justifyContent: "space-between" }}>

                <div>
                  <h3>Student ID: {sub.student_id}</h3>
                  <p>Subject: {sub.subject_id}</p>
                </div>

                <button
                  className="btn btn-green"
                  onClick={() => approve(sub.submission_id)}
                >
                  Approve
                </button>

              </div>

              <table className="table">

                <thead>
                  <tr>
                    <th>Question</th>
                    <th>AI Marks</th>
                    <th>Final Marks</th>
                    <th>Action</th>
                  </tr>
                </thead>

                <tbody>
                  {sub.questions.map((q, i) => (
                    <tr key={i}>

                      <td>{q.question}</td>
                      <td>{q.ai_marks}</td>
                      <td>{q.final_marks}</td>

                      <td>
                        <button
                          className="btn btn-yellow"
                          onClick={() => openModal(sub.submission_id, q.question)}
                        >
                          Modify
                        </button>
                      </td>

                    </tr>
                  ))}
                </tbody>

              </table>

            </div>

          ))}

        </div>

      </div>

      <MarksModal
        open={modalOpen}
        onClose={() => setModalOpen(false)}
        submission_id={selected.submission_id}
        question={selected.question}
      />

    </div>
  )
}