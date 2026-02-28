from services.gemini_service import ask_gemini


def generate_clarification(question, intent, entities, tool_registry):

    tools = list(tool_registry.keys())

    prompt = f"""
You are a clarification agent.

User question:
{question}

Intent:
{intent}

Entities:
{entities}

Available tools:
{tools}

The question is ambiguous.

Generate ONE concise clarification question.
Ask what is missing.

Return plain text only.
"""

    try:
        q = ask_gemini(prompt)
        if q:
            return q.strip()
    except Exception:
        pass

    # fallback (global safe)
    return "Could you clarify your request?"