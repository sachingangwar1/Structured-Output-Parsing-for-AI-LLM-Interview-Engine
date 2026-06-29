def validate(data):

    errors = []

    if not isinstance(data["question"], str):
        errors.append("Invalid question")

    if not isinstance(data["candidate_answer"], str):
        errors.append("Invalid candidate_answer")

    if not isinstance(data["feedback"], str):
        errors.append("Invalid feedback")

    if not isinstance(data["follow_up_question"], str):
        errors.append("Invalid follow_up_question")

    if not isinstance(data["score"], (int, float)):
        errors.append("Score must be numeric")

    if isinstance(data["score"], (int, float)):
        if not (0 <= data["score"] <= 10):
            errors.append("Score must be between 0 and 10")

    return errors