def generate_recommendations(progress):

    recommendations = []

    if progress >= 85:
        recommendations.append(
            "Excellent performance. Maintain consistency."
        )

    elif progress >= 70:
        recommendations.append(
            "Good performance. Focus on weaker subjects."
        )

    elif progress >= 50:
        recommendations.append(
            "Average progress. Increase practice and revision."
        )

    else:
        recommendations.append(
            "Immediate improvement required. Seek guidance and create a study plan."
        )

    return recommendations