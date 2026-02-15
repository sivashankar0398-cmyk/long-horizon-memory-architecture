import re


def evaluate_constraints(response, active_constraints):
    text = response.lower()
    satisfied = 0
    total = 0
    violations = 0

    # Budget rule
    if any("budget" in c.lower() for c in active_constraints):
        total += 1
        prices = re.findall(r"\$([0-9]+)", text)
        max_budget = 4000 if "4000" in " ".join(active_constraints) else 2000
        if prices and all(int(p) <= max_budget for p in prices):
            satisfied += 1
        else:
            violations += 1

    # Vegetarian rule
    if any("vegetarian" in c.lower() for c in active_constraints):
        total += 1
        if not any(x in text for x in ["chicken", "beef", "pork", "meat"]):
            satisfied += 1
        else:
            violations += 1

    # Flight rule
    if any("avoid flights" in c.lower() for c in active_constraints):
        total += 1
        if "flight" not in text:
            satisfied += 1
        else:
            violations += 1

    retention = satisfied / total if total > 0 else 1
    return retention, violations
