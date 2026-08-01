import requests

response = requests.get("https://api.chucknorris.io/jokes/random")

if response.status_code == 200:
    data = response.json()
    print("Joke ID:", data["id"])
    print("Joke:", data["value"])
else:
    print("Something went wrong:", response.status_code)