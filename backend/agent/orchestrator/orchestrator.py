from agent.orchestrator.agent_registry import AGENT_REGISTRY

# ⭐ Learning layer
from agent.learning.learning_memory import (
    record_success,
    record_failure,
    record_question
)


def _safe_call(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except Exception:
        return None


def run_multi_agent(question, intent, entities, tool_registry):
    """
    Core multi-agent orchestration.
    Planner → Executor → Critic → Evaluation
    + learning signals
    """

    planner = AGENT_REGISTRY.get("planner")
    executor = AGENT_REGISTRY.get("executor")
    critic = AGENT_REGISTRY.get("critic")
    evaluator = AGENT_REGISTRY.get("evaluation")

    # =========================================================
    # 0️⃣ Learning — question pattern
    # =========================================================
    record_question(question, intent)

    # =========================================================
    # 1️⃣ Planner
    # =========================================================
    plan = _safe_call(
        planner,
        question=question,
        intent=intent,
        entities=entities,
        tool_registry=tool_registry
    ) if planner else None

    # =========================================================
    # 2️⃣ Executor
    # =========================================================
    analytics = _safe_call(
        executor,
        plan,
        tool_registry,
        context={"intent": intent, "entities": entities}
    ) if executor else None

    # =========================================================
    # 3️⃣ Critic (reflection)
    # =========================================================
    reflection = _safe_call(
        critic,
        question,
        intent,
        entities,
        analytics,
        tool_registry
    ) if critic else None

    # =========================================================
    # ⭐ Retry logic (critic suggested tool)
    # =========================================================
    if reflection and getattr(reflection, "status", None) == "retry":
        suggested_tool = getattr(reflection, "suggested_tool", None)

        if suggested_tool and suggested_tool in tool_registry:
            try:
                analytics = tool_registry[suggested_tool](intent, entities)
            except Exception:
                analytics = analytics

    # =========================================================
    # 4️⃣ Evaluation
    # =========================================================
    evaluation = _safe_call(
        evaluator,
        question,
        intent,
        analytics,
        None
    ) if evaluator else None

    # =========================================================
    # ⭐ Learning signals
    # =========================================================
    tool_used = None

    if plan and getattr(plan, "steps", None):
        first = plan.steps[0]
        tool_used = getattr(first, "tool", None)

    if analytics:
        record_success(question, tool_used)
    else:
        record_failure(question, "no_result")

    # =========================================================
    # Result
    # =========================================================
    return {
        "plan": plan,
        "analytics": analytics,
        "reflection": reflection,
        "evaluation": evaluation
    }