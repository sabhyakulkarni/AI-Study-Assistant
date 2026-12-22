import os
import google
import google.genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
application_key = os.getenv("GEMINI_API_KEY")

client = google.genai.Client(api_key = application_key)

func_dec = types.FunctionDeclaration(
    name="search", 
    description="Search the web for up-to-date facts, recent events, or research.",
    parameters={"type":"object", "properties":{"query":{"type":"string","description": "The search key words or look up questions"}}, "required":["query"]}
    )

search_tool = types.Tool(function_declarations=[func_dec])

user_question = str(input("Hi! ask your question?\n"))
response = client.models.generate_content(model="gemini-3.5-flash-lite",contents=user_question,config=types.GenerateContentConfig(tools=[search_tool]))
if response.function_calls:
    print(response.function_calls)
else:
    print(response.text)