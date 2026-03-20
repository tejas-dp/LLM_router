def classify_question(question: str) -> str:
    question_lower = question.lower()
    length = len(question.split())

    # Keyword-based enhancement
    if any(word in question_lower for word in ["define", "what is", "who is"]):
        return "simple"
    elif any(word in question_lower for word in ["explain", "how", "why"]):
        return "medium"
    elif length > 20:
        return "complex"

    # Length fallback
    if length < 8:
        return "simple"
    elif length < 20:
        return "medium"
    else:
        return "complex"


def get_model(complexity: str) -> str:
    if complexity == "simple":
        return "gpt-4o-mini"
    else:
        return "gpt-4.1"