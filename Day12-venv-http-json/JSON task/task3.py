import requests
import json

def get_post_details(post_id):
    
    url=f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    
    response=requests.get(url)
    
    post=response.json()
    
    return post

result=get_post_details(12)
print(json.dumps(result,indent=4))