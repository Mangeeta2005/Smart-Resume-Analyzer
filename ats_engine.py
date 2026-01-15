def ats_score(semantic_score, matched_skills, missing_skills):
    score = semantic_score

    if len(matched_skills) >= 5:
        score += 5
    if len(missing_skills) > 5:
        score -= 5

    score = min(100, max(0, score))

    recommendations = []
    for skill in missing_skills:
        recommendations.append(f"Learn {skill} to improve job compatibility")

    return round(score, 2), recommendations
