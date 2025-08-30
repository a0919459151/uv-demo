import requests
import json

url = "https://api.github.com"
response = requests.get(url)

data = response.json()

# print pretty
print(json.dumps(data, indent=4, ensure_ascii=False))
