def recommend_users(users, graph, target):

    target_interests = set(users[target]["interests"])
    recommendations = []

    for user_id, profile in users.items():

        if user_id == target:
            continue

        if user_id in graph[target]:
            continue

        common = target_interests.intersection(
            set(profile["interests"])
        )

        score = len(common)

        if score > 0:
            recommendations.append((user_id, score))

    recommendations.sort(key=lambda x: x[1], reverse=True)

    return recommendations