def generate_study_plan(topic_data):

    sorted_topics = sorted(topic_data.items(), key=lambda x: x[1], reverse=True)

    plan_list = []

    for topic, score in sorted_topics:
        if score > 0:
            plan_list.append({"topic": topic, "priority": "High" if score > 4 else "Medium" if score > 2 else "Low", "frequency": score})

    if not plan_list:
        plan_list = [{"topic": "General Revision", "priority": "High", "frequency": 1}]

    return {
        "study_plan": plan_list,
        "total_topics": len(plan_list),
        "recommendation": "Focus on these topics for optimal exam preparation"
    }

