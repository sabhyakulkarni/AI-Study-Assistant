import requests

# Challenge 1: Extract "title" from Your GET Request
req = requests.get("https://jsonplaceholder.typicode.com/posts/7")
# /post = posts folder where you wanna GET your data
# /post/7: A specific item you wanna get inside the folder
# print(req.status_code)
# print(req.json()["title"])

# Challenge 2: Send a POST Request (Simulating an AI Chat Call)
# req = requests.post("https://jsonplaceholder.typicode.com/posts" , json={"role" : "user", "content" : "Hello AI !"}, headers={"Authorization" : "Bearer test_key_123"})
# t=since jsonplaceholder is a dummy server you can use any authorization, but in openai/ googlesdk you will get a generated id when you sign up
# print(req.status_code)
# print(req.json())
