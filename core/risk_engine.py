def calculate_risk(results, nonce_data):

    score = 0
    max_score = 0

    # Each exploit test contributes 3 points
    for test, result in results.items():
        max_score += 3
        if result.get("executed"):
            score += 3

    # Nonce reuse contributes 2 points
    max_score += 2
    if nonce_data.get("reused"):
        score += 2

    # Calculate percentage
    percentage = (score / max_score) * 100 if max_score > 0 else 0

    # Risk classification
    if percentage >= 70:
        level = "High Risk"
    elif percentage >= 40:
        level = "Moderate Risk"
    else:
        level = "Low Risk"

    return {
        "score": score,
        "max_score": max_score,
        "percentage": round(percentage, 2),
        "level": level
    }
