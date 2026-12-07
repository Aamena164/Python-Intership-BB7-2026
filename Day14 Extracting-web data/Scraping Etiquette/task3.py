import requests

# Website URL
url = "https://httpbin.org/headers"

# Custom User-Agent
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

# Send GET request
response = requests.get(url, headers=headers)

# Convert response into JSON
data = response.json()

# Extract User-Agent
user_agent = data["headers"]["User-Agent"]

# Print result
print("Status Code:", response.status_code)
print("User-Agent received by server:", user_agent)
