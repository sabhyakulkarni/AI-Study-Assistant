import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Challenge 1: Load & Verify Your Secret API Key Safely
load_dotenv() # without this getenv returns none, load_dotenv loads the .env file for this session and in this file so the variable name(gemini_api_key) can be read and value can be retrieved
if (os.getenv("GEMINI_API_KEY")) == None:
    print("Error")
else:
    application_key = os.getenv("GEMINI_API_KEY")
    # print("working")

# Challenge 2: Make Your First Live Gemini API Call
# step 1: create gemini client using the api key 
try:
    client = genai.Client(api_key=application_key)

    # step 2: sending prompt
    user_prompt = str(input("Ask your question? "))
    result = client.models.generate_content(model="gemini-3.5-flash-lite",contents=user_prompt)
    # print(result.text)

except Exception as e:
    print("API call failed: ",e)

# Challenge 3: Add System Instructions & Temperature
result = client.models.generate_content(config=types.GenerateContentConfig(system_instruction="you are a personal tutor. Answer in max 2 bullet points and always include a tiny code example.",temperature=0.2), model = "gemini-3.5-flash-lite", contents=user_prompt)
print(result.text)

# challenge 4:
print("Prompt token count:",result.usage_metadata.prompt_token_count) 
print("Thoughts token count:",result.usage_metadata.thoughts_token_count)
print("Candidates token count:",result.usage_metadata.candidates_token_count) 