import json

def get_obligations(status: str = None, category: str = None) -> list[dict]:
    
    with open("data/obligations.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    if status is not None:
        data = [item for item in data if item["status"] == status]

    if category is not None:
        data = [item for item in data if item["category"] == category]

    return data