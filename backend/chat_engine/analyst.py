def analyze_question(question, profile):

    question = question.lower()

    if "trend" in question:
        return "Showing revenue trend over time."

    if "drop" in question:
        return "Revenue drop may be caused by price changes or lower marketing spend."

    if "predict" in question:
        return "Running forecasting model for future predictions."

    return "I am analyzing your dataset."