context = {
    "intent": None,
    "entities": {},
    "metric": None
}

def update_context(intent, entities):
    context["intent"] = intent
    context["entities"] = entities
    context["metric"] = intent.get("metric")

def get_context():
    return context