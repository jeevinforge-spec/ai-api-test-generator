# AI API Test Case Generator

An AI-powered tool that parses OpenAPI/Swagger specifications and 
automatically generates test cases, including edge cases, using an LLM.

## Status
🚧 Work in progress — Day 1 of build

## Planned Features
- Parse OpenAPI/Swagger specs
- Generate standard and edge-case test scenarios via LLM
- Output test cases in a structured, usable format

## Tech Stack
- Python
- FastAPI
- LLM API (Claude / OpenAI)
- Swagger/OpenAPI parsing

## Setup
\`\`\`bash
python -m venv aitest-env
source aitest-env/bin/activate  # Windows: aitest-env\Scripts\activate
pip install -r requirements.txt
\`\`\`
