import { useEffect, useState } from "react";
import ChartRenderer from "./ChartRenderer";
import ReasoningPanel from "./ReasoningPanel";

export default function Message({ msg }) {
  const isUser = msg.role === "user";

  const [displayText, setDisplayText] = useState(
    isUser ? msg.text : ""
  );

  // ⭐ streaming assistant text (only if plain text)
  useEffect(() => {
    if (isUser) return;
    if (typeof msg.text !== "string") return;

    let i = 0;
    setDisplayText("");

    const interval = setInterval(() => {
      setDisplayText((prev) => prev + msg.text[i]);
      i++;

      if (i >= msg.text.length) clearInterval(interval);
    }, 12);

    return () => clearInterval(interval);
  }, [msg.text, isUser]);

  const renderInsight = () => {
    // Structured insight
    if (typeof msg.text === "object") {
      return (
        <div>
          {msg.text.key_insight && (
            <p><b>Key insight:</b> {msg.text.key_insight}</p>
          )}

          {msg.text.explanation && (
            <p><b>Explanation:</b> {msg.text.explanation}</p>
          )}

          {msg.text.suggested_action && (
            <p><b>Suggested action:</b> {msg.text.suggested_action}</p>
          )}
        </div>
      );
    }

    return <div>{displayText}</div>;
  };

  return (
    <div
      style={{
        display: "flex",
        justifyContent: isUser ? "flex-end" : "flex-start",
        marginBottom: 18
      }}
    >
      <div
        className="glass glow"
        style={{
          maxWidth: "70%",
          padding: 16,
          borderRadius: 16,
          background: isUser
            ? "linear-gradient(135deg,#2563eb,#4f46e5)"
            : "rgba(255,255,255,0.05)",
          color: "white"
        }}
      >
        {renderInsight()}

        {/* Chart */}
        {!isUser && msg.analytics && (
          <div style={{ marginTop: 12 }}>
            <ChartRenderer analytics={msg.analytics} />
          </div>
        )}

        {/* ⭐ Reasoning panel */}
        {!isUser && (
          <ReasoningPanel
            plan={msg.plan}
            reflection={msg.reflection}
            analytics={msg.analytics}
          />
        )}
      </div>
    </div>
  );
}