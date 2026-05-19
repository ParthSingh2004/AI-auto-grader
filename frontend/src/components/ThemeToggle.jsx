export default function ThemeToggle() {

  const toggle = () => {
    const current = localStorage.getItem("theme")

    if (current === "dark") {
      document.body.classList.remove("dark")
      localStorage.setItem("theme", "light")
    } else {
      document.body.classList.add("dark")
      localStorage.setItem("theme", "dark")
    }
  }

  return (
    <button onClick={toggle} className="btn btn-blue">
      Toggle Theme
    </button>
  )
}