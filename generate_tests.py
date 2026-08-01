import os
from dotenv import load_dotenv
import anthropic

# Load the API key from .env
load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

client = anthropic.Anthropic(api_key=api_key)

def generate_test_cases(method, endpoint, summary):
    prompt = f"""You are a QA engineer. Generate 3 concise test cases 
(including at least one edge case) for this API endpoint:

Method: {method}
Endpoint: {endpoint}
Description: {summary}

Format as a numbered list, each with: Test name, Steps, Expected result."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text

# Quick test with one endpoint
if __name__ == "__main__":
    result = generate_test_cases("GET", "/pet/{petId}", "Find pet by ID")
    print(result)