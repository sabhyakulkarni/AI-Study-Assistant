import os
from dotenv import load_dotenv
from google import genai 
from google.genai import types 
import json
import time 
load_dotenv()
if os.getenv("GEMINI_API_KEY") == None:
    print("An error occured !")
else:
    application_key = os.getenv("GEMINI_API_KEY")

def get_embedding(client, text, task_type = "RETRIEVAL_DOCUMENT"):
    result=client.models.embed_content(model="gemini-embedding-001", config=types.EmbedContentConfig(task_type=task_type),contents=text)
    return result.embeddings[0].values

client = genai.Client(api_key=application_key)
with open("chunks.json","r") as fp:
    chunks = json.load(fp)
    for chunk in chunks:
        text = chunk["text"]
        chunk["embedding"] = get_embedding(client,text)
        print(f"Embedded {chunk["chunk_id"]} (dim = {len(chunk["embedding"])})")
        time.sleep(0.7)
    with open("embeddings_json.json","w") as fp:
        json.dump(chunks,fp,indent=2)