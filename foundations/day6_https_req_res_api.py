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

# Challenge 3: Handle a 404 Not Found / Bad Status Code
r = requests.get("https://jsonplaceholder.typicode.com/posts/900")
# if r.status_code == 200 or r.status_code == 201:
#     print(r.json()["title"])
# else:
#     print("Request failed with status:", r.status_code)

# Challenge 4: Send User Input as a Simulated AI Payload (POST)
# user_prompt = str(input("Hi User, Enter your prompt: "))
# payload = {"model":"gemini-2.5-flash", "messages": [{"role" : "user" , "content" : user_prompt}]}

# send_req = requests.post("https://jsonplaceholder.typicode.com/posts", json = payload, headers={"Authorization" : "Test Key 234"})

# print(send_req.json()["messages"][0]["content"])

# Challenge 5: Protect an API Call Against Timeouts & Network Drops (try/except)
def safe_post(url, payload):
    try:
        send_post_request = requests.post(url,json = payload, timeout=5)
        print(send_post_request.json()["messages"][0]["content"])

    except Exception:
        print("Either timeout or some other error occured please try again later")

# url = "https://jsonplaceholder.typicode.com/posts"
url = "https://invalid-domain-test-12345.com" 
user_prompt = str(input("Hi User, Enter your prompt: ")) 
payload = {"model":"gemini-2.5-flash", "messages": [{"role" : "user" , "content" : user_prompt}]}
safe_post(url,payload)
        
