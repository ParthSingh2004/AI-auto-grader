import { useState } from "react"
import Sidebar from "../components/Sidebar"
import Navbar from "../components/Navbar"

export default function Settings() {

  const [strictness, setStrictness] = useState(3)

  return (
    <div className="flex">

      <Sidebar role={localStorage.getItem("role")} />

      <div className="flex-1 ml-60 min-h-screen">

        <Navbar title="Settings" />

        <div className="p-6 space-y-6">

          {/* STRICTNESS CONTROL */}
          <div className="bg-[var(--card)] p-5 rounded-xl shadow">

            <h2 className="font-semibold mb-4">
              AI Checking Strictness
            </h2>

            <input
              type="range"
              min="1"
              max="5"
              value={strictness}
              onChange={(e) => setStrictness(e.target.value)}
              className="w-full"
            />

            <p className="mt-2 text-sm text-gray-500">
              Current Level: {strictness}
            </p>

          </div>

        </div>

      </div>

    </div>
  )
}