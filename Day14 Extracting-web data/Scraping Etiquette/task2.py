
import requests
import time

# List of URLs
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

# Loop through URLs
for url in urls:

    # Send GET request
    response = requests.get(url)

    # Print status code
    print("URL:", url)
    print("Status Code:", response.status_code)

    # Wait for 2 seconds
    time.sleep(2)
