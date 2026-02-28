from collections import defaultdict

LEARNING_MEMORY = {
    "question_patterns": [],
    "tool_usage": defaultdict(int),
    "failures": [],
    "success": []
}


def record_success(question, tool):
    LEARNING_MEMORY["success"].append({
        "question": question,
        "tool": tool
    })

    if tool:
        LEARNING_MEMORY["tool_usage"][tool] += 1


def record_failure(question, reason=None):
    LEARNING_MEMORY["failures"].append({
        "question": question,
        "reason": reason
    })


def record_question(question, intent):
    LEARNING_MEMORY["question_patterns"].append({
        "question": question,
        "intent": intent
    })


def get_learning_snapshot():
    return {
        "questions_seen": len(LEARNING_MEMORY["question_patterns"]),
        "top_tools": dict(sorted(
            LEARNING_MEMORY["tool_usage"].items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]),
        "failures": len(LEARNING_MEMORY["failures"]),
        "success": len(LEARNING_MEMORY["success"])
    }