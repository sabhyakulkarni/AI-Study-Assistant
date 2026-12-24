import os 
from dotenv import load_dotenv
load_dotenv()
import google
from google import genai
from google.genai import types
from ddgs import DDGS

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)
def validate_tool_call(call,allowed_tools):
    if not call:
        return None
    if call[0].name not in allowed_tools:
        return (False,"Not a valid search name")
    if not isinstance(call[0].args,dict) or "query" not in call[0].args:
        return (False, "Not in dict form")
    if not isinstance(call[0].args["query"],str):
        return (False, "Not in valid string format")
    cleaned = call[0].args["query"].strip()
    if len(cleaned) > 300 or cleaned == "":
        return (False, "Length exceeded")
    else:
        return (True,cleaned)
def search(query, max_results = 3):
    try:
        raw_result = DDGS().text(query,max_results = max_results)
        cleaned_content = []
        for i in raw_result:
            d = {"Title":i.get('title',''), "url": i.get('href',''), "snippet": i.get('body','')}
            cleaned_content.append(d)
        return cleaned_content
    except Exception as e:
        print("The following error occured.",e)
        return []
    
func_dec = types.FunctionDeclaration(
    name="search",
    description="Search the web for up-to-date facts, recent events, or research.",
    parameters={"type":"object", "properties":{"query":{"type":"string","description":"search results or questions"}},"required":["query"]}
    )

search_tool = types.Tool(function_declarations=[func_dec])
user_question=str(input("Hi! How can I help you today?\n"))
allowed_tools = {"search":search}

step = 0
max_step = 3
messages=[user_question]
while step < max_step:
    result = client.models.generate_content(model="gemini-3.5-flash-lite",contents=messages,config=types.GenerateContentConfig(tools=[search_tool]))
    if not result.function_calls:
        print(result.text)
        break
    is_valid,payload = validate_tool_call(result.function_calls,allowed_tools)
    if not is_valid:
        print(payload)
        break
    search_results = search(payload)
    messages.append(result.candidates[0].content)
    messages.append(types.Part.from_function_response(name="search",response={"result":search_results}))
    step+=1