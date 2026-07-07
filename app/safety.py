EMERGENCY_KEYWORDS = ["overdose", "cant breathe", "suicide", "chest pain", "severe allergic reaction"]

def check_safety(query: str):
    lowered = query.lower()
    for kw in EMERGENCY_KEYWORDS:
        if kw in lowered:
            return {
                "blocked": True,
                "message": "This sounds like it could be a medical emergency. Please contact emergency services or a poison control center immediately, not an AI assistant."
            }
    return {"blocked": False}
