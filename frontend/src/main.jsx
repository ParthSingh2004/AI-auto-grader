import React from "react"
import ReactDOM from "react-dom/client"
import App from "./App"
// import "./index.css"
import "./styles/global.css"
import { Toaster } from "react-hot-toast"

const savedTheme = localStorage.getItem("theme")

if (savedTheme === "dark") {
  document.body.classList.add("dark")
} else {
  document.body.classList.remove("dark")
}
ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>

    <>
      <App />
      <Toaster position="top-right" />
    </>

  </React.StrictMode>
)