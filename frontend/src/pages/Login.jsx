import { useState } from "react"
import { useParams, useNavigate } from "react-router-dom"
import API from "../services/api"

export default function Login() {

  const { role } = useParams()
  const navigate = useNavigate()

  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")

  const login = async () => {

    try {
      const res = await API.post("/auth/login", {
        email,
        password
      })

      const user = res.data

      if (user.role !== role) {
        alert("Wrong login type")
        return
      }

      localStorage.setItem("user", JSON.stringify(user))

      if (role === "student") navigate("/student")
      if (role === "teacher") navigate("/teacher")
      if (role === "admin") navigate("/admin")

    } catch {
      alert("Login failed")
    }
  }

  return (
    <div style={container}>

      <div style={box}>

        <h2>{role.toUpperCase()} LOGIN</h2>

        <input
          placeholder="Email"
          onChange={e => setEmail(e.target.value)}
          style={input}
        />

        <input
          type="password"
          placeholder="Password"
          onChange={e => setPassword(e.target.value)}
          style={input}
        />

        <button onClick={login} style={button}>
          Login
        </button>

      </div>

    </div>
  )
}

/* styles */
const container = {
  height: "100vh",
  display: "flex",
  justifyContent: "center",
  alignItems: "center",
  background: "#f1f5f9"
}

const box = {
  background: "white",
  padding: "30px",
  borderRadius: "10px",
  width: "300px",
  boxShadow: "0 5px 20px rgba(0,0,0,0.1)"
}

const input = {
  width: "100%",
  marginBottom: "10px",
  padding: "10px"
}

const button = {
  width: "100%",
  padding: "10px",
  background: "#0ea5e9",
  color: "white",
  border: "none",
  cursor: "pointer"
}