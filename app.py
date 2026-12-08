import requests
r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=10)
j = r.json()
print(j["setup"], "-", j["punchline"])
