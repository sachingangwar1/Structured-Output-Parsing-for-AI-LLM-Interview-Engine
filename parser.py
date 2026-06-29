import json
import re

REQUIRED_FIELDS = [
    "question",
    "candidate_answer",
    "score",
    "feedback",
    "follow_up_question"
]


def extract_json(text):

    # Remove markdown code blocks
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # Find first JSON object
    match = re.search(r"\{./*\}", text, re.DOTALL)

    if not match:
        raise ValueError("No JSON found")

    json_text = match.group()

    return json.loads(json_text)


def parse_output(raw_text):

    data = extract_json(raw_text)

    for field in REQUIRED_FIELDS:
        if field not in data:
            data[field] = None

    return data


if __name__ == "__main__":

    with open("C:\\Users\\ASUS\\Documents\\Dadroit JSON Generator\\sample_input.txt", "r", encoding="utf-8") as f:
        raw = f.read()

    result = parse_output(raw)

    print(json.dumps(result, indent=4))