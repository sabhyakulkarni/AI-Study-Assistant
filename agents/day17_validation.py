import os
import google
import google.genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
application_key = os.getenv("GEMINI_API_KEY")
client = google.genai.Client(api_key=application_key)

def validate_tool_call(call,allowed_tools):
    if not call:
        return None
    
    if call[0].name not in allowed_tools:
        return (False, "This is not a valid search function")
    
    if not isinstance(call[0].args,dict) or "query" not in call[0].args:
        return (False,"Not in valid form")
    
    if not isinstance(call[0].args["query"],str):
        return (False, "Not in valid form")
    
    cleaned = call[0].args["query"].strip()
    
    if len(cleaned) > 300 or cleaned == "":
        return (False, "Length Exceeded")
    else:
        return (True,cleaned)
    
# func_dec = types.FunctionDeclaration(
#     name = "search",
#     description = "search the web for up-to-date facts and return precise answers",
#     parameters = {"type":"object", "properties":{"query" : {"type":"string", "description":"the search key words or look up questions"}},"required" : ["query"]}
# )

    
func_dec = types.FunctionDeclaration(
    name = "broken",
    description = "search the web for up-to-date facts and return precise answers",
    parameters = {"type":"object", "properties":{"query" : {"type":"string", "description":"the search key words or look up questions"}},"required" : ["query"]}
)
search_tool = types.Tool(function_declarations=[func_dec])
user_question = str(input("Hi! Please ask your question?\n"))
result = client.models.generate_content(model="gemini-3.5-flash-lite",contents=user_question,config=types.GenerateContentConfig(tools=[search_tool]))
# print(result.function_calls[0])

def search(query):
    print(f"search results for {query}")
allowed_tools = {"search":search}

print(validate_tool_call(result.function_calls,allowed_tools))

