import requests
from generate_tests import generate_test_cases

SWAGGER_URL = "https://petstore.swagger.io/v2/swagger.json"

def get_endpoints():
    response = requests.get(SWAGGER_URL)
    spec = response.json()
    return spec.get("paths", {})

def main():
    paths = get_endpoints()
    
    # Limit to first 3 endpoints for now (to control API costs while testing)
    count = 0
    for endpoint, methods in paths.items():
        for method, details in methods.items():
            if count >= 3:
                return
            summary = details.get("summary", "No summary")
            print(f"\n{'='*60}")
            print(f"Generating tests for: {method.upper()} {endpoint}")
            print('='*60)
            
            test_cases = generate_test_cases(method.upper(), endpoint, summary)

            with open("test_cases_output.md", "a", encoding="utf-8") as f:
                f.write(f"\n## {method.upper()} {endpoint}\n")
                f.write(f"{summary}\n\n")
                f.write(test_cases)
                f.write("\n\n---\n")
            
            count += 1

if __name__ == "__main__":
    main()