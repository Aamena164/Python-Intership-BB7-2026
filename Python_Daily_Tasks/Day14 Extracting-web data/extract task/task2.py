
import requests
from bs4 import BeautifulSoup

# Step 1: Website URL
url = "https://example.com"

# Step 2: Send GET request
response = requests.get(url, timeout=10)

# Step 3: Check response status
print("Status Code:", response.status_code)
print("Website URL:", response.url)

if response.status_code == 200:

    # Step 4: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 5: Display HTML for checking
    print("\nHTML Content:")
    print(response.text[:1500])

    # Step 6: Extract main title
    title = soup.find("title")

    if title:
        print("\nMain Title:", title.text.strip())
    else:
        print("\nMain Title not found")

    # Step 7: Extract first link
    link = soup.find("a",href=True)

    if link :
        print("Link Destination:", link.get("href").strip())
    else:
        print("Link not found")

else:
    print("Failed to fetch webpage")
