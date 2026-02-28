def build_timeline(
    question,
    intent,
    plan,
    analytics,
    reflection,
    evaluation,
    triggers
):
    """
    Build reasoning timeline for UI / demo.
    """

    timeline = []

    # 1️⃣ Intent
    timeline.append({
        "step": "intent",
        "title": "Intent detected",
        "data": intent
    })

    # 2️⃣ Planner
    if plan:
        timeline.append({
            "step": "planner",
            "title": "Planner decision",
            "data": plan.model_dump() if hasattr(plan, "model_dump") else plan
        })

    # 3️⃣ Execution
    timeline.append({
        "step": "execution",
        "title": "Tool execution result",
        "data": analytics
    })

    # 4️⃣ Reflection
    if reflection:
        timeline.append({
            "step": "reflection",
            "title": "Critic review",
            "data": reflection.model_dump() if hasattr(reflection, "model_dump") else reflection
        })

    # 5️⃣ Evaluation
    if evaluation:
        timeline.append({
            "step": "evaluation",
            "title": "Quality evaluation",
            "data": evaluation.model_dump() if hasattr(evaluation, "model_dump") else evaluation
        })

    # 6️⃣ Triggers
    if triggers:
        timeline.append({
            "step": "triggers",
            "title": "Autonomous triggers fired",
            "data": triggers
        })

    return timeline