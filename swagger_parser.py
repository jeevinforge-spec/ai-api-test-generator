import requests
import json

# Public sample Swagger spec (Swagger Petstore - a standard demo API)
SWAGGER_URL = "https://petstore.swagger.io/v2/swagger.json"

response = requests.get(SWAGGER_URL)
spec = response.json()

paths = spec.get("paths", {})

print(f"Found {len(paths)} endpoints:\n")

for endpoint, methods in paths.items():
    for method, details in methods.items():
        summary = details.get("summary", "No summary")
        print(f"{method.upper():6} {endpoint:30} — {summary}")