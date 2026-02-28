import { useState } from "react";
import { sendMessage } from "../api/client";
import Message from "./Message";

const SUGGESTIONS = [
  "Failure rate for P2P",
  "Average amount for food",
  "Compare food vs shopping",
  "Weekend transactions",
  "Any unusual failure spikes?"
];

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  // safe parse helper
  const parseInsight = (raw) => {
    try {
      if (typeof raw !== "string") return raw;

      const cleaned = raw
        .replace(/```json/g, "")
        .replace(/```/g, "")
        .trim();

      return JSON.parse(cleaned);
    } catch {
      return raw;
    }
  };

  const handleSend = async (textOverride) => {
    const text = textOverride ?? input;
    if (!text || loading) return;

    const userMsg = { role: "user", text };
    setMessages((m) => [...m, userMsg]);
    setLoading(true);

    try {
      const res = await sendMessage(text);

      const insightText = parseInsight(res.data.response);

      const assistantMsg = {
        role: "assistant",
        text: insightText,
        analytics: res.data.analytics,
        plan: res.data.plan,
        reflection: res.data.reflection
      };

      setMessages((m) => [...m, assistantMsg]);

    } catch (e) {
      console.error(e);
    }

    setInput("");
    setLoading(false);
  };

  const onEnter = (e) => {
    if (e.key === "Enter") handleSend();
  };

  return (
    <div
      style={{
        maxWidth: 900,
        margin: "auto",
        padding: 24,
        minHeight: "100vh"
      }}
    >
      <h2 style={{ marginBottom: 16 }}>InsightX Analytics Assistant</h2>

      {/* messages */}
      <div style={{ minHeight: 450 }}>
        {messages.map((m, i) => (
          <Message key={i} msg={m} />
        ))}

        {loading && (
          <div style={{ opacity: 0.6, paddingLeft: 6 }}>
            AI thinking…
          </div>
        )}
      </div>

      {/* suggestions */}
      <div
        style={{
          display: "flex",
          gap: 10,
          flexWrap: "wrap",
          marginBottom: 12
        }}
      >
        {SUGGESTIONS.map((s, i) => (
          <button
            key={i}
            onClick={() => handleSend(s)}
            className="glass glow"
            style={{
              borderRadius: 999,
              padding: "8px 14px",
              cursor: "pointer",
              background: "rgba(255,255,255,0.05)",
              border: "1px solid rgba(255,255,255,0.08)",
              color: "white"
            }}
          >
            {s}
          </button>
        ))}
      </div>

      {/* input */}
      <div style={{ display: "flex", gap: 10 }}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onEnter}
          placeholder="Ask analytics question…"
          style={{
            flex: 1,
            padding: 14,
            borderRadius: 12,
            border: "1px solid rgba(255,255,255,0.15)",
            background: "rgba(255,255,255,0.05)",
            color: "white"
          }}
        />

        <button
          onClick={() => handleSend()}
          disabled={loading}
          style={{
            padding: "0 18px",
            borderRadius: 12,
            background: "linear-gradient(135deg,#2563eb,#4f46e5)",
            border: "none",
            color: "white",
            fontWeight: 600,
            cursor: "pointer"
          }}
        >
          Send
        </button>
      </div>
    </div>
  );
}