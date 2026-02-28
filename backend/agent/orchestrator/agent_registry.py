from agent.planner.planner import generate_plan
from agent.executor.executor import execute_plan
from agent.reflection.reflector import reflect_on_result
from agent.discovery.discovery_engine import discover_insights
from agent.storytelling.storyteller import generate_story
from agent.evaluation.evaluator import evaluate_response


AGENT_REGISTRY = {
    "planner": generate_plan,
    "executor": execute_plan,
    "critic": reflect_on_result,
    "discovery": discover_insights,
    "story": generate_story,
    "evaluation": evaluate_response,
}