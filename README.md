# Structured-Output-Parsing-for-AI-LLM-Interview-Engine
# Structured Output Parser

## Problem Statement

This project parses AI-generated interview responses into a structured JSON format suitable for downstream evaluation.

## Features

- Extract JSON from Markdown responses
- Validate required fields
- Handle malformed outputs
- Fill missing keys with null
- Score validation (0–10)
- Ready for integration into AI Interview Engine

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python parser.py
```

## Test

```bash
python tests.py
```

## Sample JSON Output

```json
{
  "question": "What is Python?",
  "candidate_answer": "Programming language",
  "score": 8,
  "feedback": "Good answer",
  "follow_up_question": "Explain lists."
}
```
