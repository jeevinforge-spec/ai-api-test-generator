# AI API Test Case Generator

An AI-powered tool that parses OpenAPI/Swagger specifications and 
automatically generates test cases, including edge cases, using an LLM.

## Status
✅ Core pipeline working: parses OpenAPI specs and generates AI-powered test cases

## How it works
1. Fetches and parses an OpenAPI/Swagger spec
2. For each endpoint, sends details to Claude
3. Claude generates test cases including edge cases
4. Results saved to `test_cases_output.md`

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
