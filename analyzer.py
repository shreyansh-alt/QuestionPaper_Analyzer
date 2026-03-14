def analyze_text(text):

    text = text.lower()

    topics = {
        "Algebra": text.count("algebra"),
        "Integration": text.count("integration"),
        "Trigonometry": text.count("trigonometry"),
        "Probability": text.count("probability"),
        "History": text.count("history"),
        "Geography": text.count("geography"),
    }

    return topics
