export default function Navbar({ title }) {
  return (
    <div className="navbar">

      <h3>{title}</h3>

      <div style={{ display: "flex", gap: "10px" }}>
        <button className="btn btn-blue">Profile</button>
      </div>

    </div>
  )
}