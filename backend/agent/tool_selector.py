from services.gemini_service import ask_gemini
from agent.registry import TOOL_NAMES


def normalize(text: str):
    return str(text).lower().strip()


def llm_select_tool(message: str):
    prompt = f"""
You are selecting an analytics tool.

User question:
{message}

Available tools:
{TOOL_NAMES}

Return ONLY the tool name.
"""

    try:
        response = ask_gemini(prompt)

        if not response:
            return None

        tool = normalize(response)

        # exact match
        if tool in TOOL_NAMES:
            return tool

        # fuzzy match
        for t in TOOL_NAMES:
            if t in tool:
                return t

    except Exception:
        pass

    return None