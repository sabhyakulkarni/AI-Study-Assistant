import numpy
import json
import math
import os
from  dotenv import load_dotenv
import google 
from google import genai
from google.genai import types

load_dotenv()
if os.getenv("GEMINI_API_KEY") == None:
    print("An error occured !")
else:
    application_key = os.getenv("GEMINI_API_KEY")

def get_embedding(client, text, task_type = "RETRIEVAL_DOCUMENT"):
    result=client.models.embed_content(model="gemini-embedding-001", config=types.EmbedContentConfig(task_type=task_type),contents=text)
    return result.embeddings[0].values

def cosine_similarity(vec_a,vec_b):
    num=0
    sum_a=0
    sum_b=0
    for i in range(0, len(vec_a)):
        num += vec_a[i] * vec_b[i]
        sum_a+=(vec_a[i]*vec_a[i])
        sum_b+=(vec_b[i] * vec_b[i])
    deno = math.sqrt(sum_a) * math.sqrt(sum_b)
    cosine_sim = num/deno
    return cosine_sim

with open("embeddings_json.json","r") as fp:
    load_embeddings = json.load(fp)

score = []
client = genai.Client(api_key = application_key)
user_input = str(input("Hi I am your study assistant!How may I help you today?\n"))
q_vec = (get_embedding(client,user_input,task_type="RETRIEVAL_QUERY"))

for chunk in load_embeddings:
    sim_score = (cosine_similarity(q_vec,chunk["embedding"]))
    score.append((sim_score,chunk))
score.sort(key=lambda x:x[0], reverse=True)

for sim_s,chunk in score[:3]:
    print(sim_s,chunk["chunk_id"],chunk["text"])