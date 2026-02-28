from typing import Any, Dict
from agent.schemas.plan_schema import ExecutionPlan


def _resolve_inputs(step, context):
    """
    Build step input dynamically.
    Supports params + entity merge + dependency outputs.
    """

    params = step.params or {}
    entities = context.get("entities", {})

    # merge entities + params
    inputs = {**entities, **params}

    # dependency injection
    if step.depends_on:
        dep_outputs = {
            dep: context.get("step_results", {}).get(dep)
            for dep in step.depends_on
        }
        inputs["_deps"] = dep_outputs

    return inputs


def execute_plan(
    plan: ExecutionPlan,
    tool_registry: Dict[str, Any],
    context: Dict[str, Any] | None = None
):
    if not plan:
        return None

    context = context or {}
    context.setdefault("step_results", {})

    last_result = None

    for step in plan.steps:

        tool_name = step.tool
        tool = tool_registry.get(tool_name)

        if not tool:
            continue

        try:
            inputs = _resolve_inputs(step, context)

            result = tool(
                context.get("intent"),
                inputs
            )

            context["step_results"][step.id] = result
            context["last_result"] = result

            last_result = result

        except Exception:
            context["step_results"][step.id] = None
            continue

    return last_result