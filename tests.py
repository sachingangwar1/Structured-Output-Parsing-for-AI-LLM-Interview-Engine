from parser import parse_output
from validator import validate

sample = """
The interview analysis is below.

```json
{
    "question":"What is OOP?",
    "candidate_answer":"Object Oriented Programming",
    "score":9,
    "feedback":"Excellent",
    "follow_up_question":"Explain inheritance."
}
"""