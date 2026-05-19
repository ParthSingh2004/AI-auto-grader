import { useState } from "react"
import toast from "react-hot-toast"
import API from "../services/api"
import "../styles/global.css"

export default function MarksModal({ open, onClose, submission_id, question }) {

  const [marks, setMarks] = useState("")
  const [reasoning, setReasoning] = useState("")
  const [loading, setLoading] = useState(false)

  if (!open) return null

  const submit = async () => {

    if (reasoning.replace(/\s/g, "").length < 20) {
      toast.error("Reasoning must be at least 20 characters")
      return
    }

    setLoading(true)

    try {
      await API.post("/teacher/modify-marks", {
        submission_id,
        question,
        new_marks: parseFloat(marks),
        reasoning
      })

      toast.success("Marks updated")
      onClose()

      setTimeout(() => window.location.reload(), 800)

    } catch {
      toast.error("Error updating marks")
    }

    setLoading(false)
  }

  return (
    <div className="modal-overlay">

      <div className="modal">

        <h2 style={{ marginBottom: "15px" }}>Modify Marks</h2>

        <input
          type="number"
          placeholder="Enter marks"
          value={marks}
          onChange={(e) => setMarks(e.target.value)}
          style={inputStyle}
        />

        <textarea
          placeholder="Enter reasoning (min 20 chars)"
          value={reasoning}
          onChange={(e) => setReasoning(e.target.value)}
          style={textareaStyle}
        />

        <div style={{ display: "flex", justifyContent: "flex-end", gap: "10px" }}>

          <button
            onClick={onClose}
            className="btn"
            style={{ background: "#e5e7eb" }}
          >
            Cancel
          </button>

          <button
            onClick={submit}
            disabled={loading}
            className="btn btn-blue"
          >
            {loading ? "Saving..." : "Save"}
          </button>

        </div>

      </div>

    </div>
  )
}

/* ---------------- INLINE STYLES ---------------- */

const inputStyle = {
  width: "100%",
  padding: "10px",
  marginBottom: "10px",
  borderRadius: "8px",
  border: "1px solid #ccc"
}

const textareaStyle = {
  width: "100%",
  padding: "10px",
  marginBottom: "15px",
  borderRadius: "8px",
  border: "1px solid #ccc",
  minHeight: "80px"
}