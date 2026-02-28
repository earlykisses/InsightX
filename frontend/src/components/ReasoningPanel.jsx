import { useState } from "react";

export default function ReasoningPanel({ plan, reflection, analytics }) {
  const [open, setOpen] = useState(false);

  if (!plan && !reflection) return null;

  return (
    <div style={{ marginTop: 10 }}>
      <button
        onClick={() => setOpen(!open)}
        style={{
          fontSize: 12,
          opacity: 0.7,
          cursor: "pointer",
          background: "transparent",
          border: "none",
          color: "#94a3b8"
        }}
      >
        {open ? "Hide reasoning" : "Show reasoning"}
      </button>

      {open && (
        <div
          className="glass"
          style={{
            marginTop: 8,
            padding: 12,
            borderRadius: 12,
            fontSize: 12,
            opacity: 0.85
          }}
        >
          <div>
            <b>Plan</b>
            <pre>{JSON.stringify(plan, null, 2)}</pre>
          </div>

          <div>
            <b>Reflection</b>
            <pre>{JSON.stringify(reflection, null, 2)}</pre>
          </div>

          <div>
            <b>Analytics</b>
            <pre>{JSON.stringify(analytics, null, 2)}</pre>
          </div>
        </div>
      )}
    </div>
  );
}