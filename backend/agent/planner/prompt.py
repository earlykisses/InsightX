def build_planner_prompt(question: str, intent: dict, entities: dict, tools: list):
    return f"""
You are an analytics planner agent.

User question:
{question}

Detected intent:
{intent}

Extracted entities:
{entities}

Available tools:
{tools}

Your job:
Create an execution plan.

Rules:
- Use only available tools
- Prefer minimal steps
- Include params when needed
- Return JSON only
- Format:

{{
  "steps": [
    {{
      "tool": "tool_name",
      "params": {{ }}
    }}
  ]
}}
"""