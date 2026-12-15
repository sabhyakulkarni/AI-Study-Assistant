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

def retrieve_top_k(client,question,chunks,k=3):
    q_vec = (get_embedding(client,question,task_type="RETRIEVAL_QUERY"))
    score=[]
    for chunk in chunks:
        sim_score = (cosine_similarity(q_vec,chunk["embedding"]))
        score.append((sim_score,chunk))
    score.sort(key=lambda x:x[0], reverse=True)
    return score[:k]

with open("embeddings_json.json","r") as fp:
    load_embeddings = json.load(fp)
client = genai.Client(api_key = application_key)
user_input = str(input("Hi I am your study assistant!How may I help you today?\n"))
top_chunks = retrieve_top_k(client,user_input,load_embeddings)
# print(top_chunks)
if top_chunks[0][0] < 0.65:
    print("I cannot find this in the given document!")
else:
    Pdfcontents=""
    for sim_score , chunk in top_chunks:
        Pdfcontents += f"[Page {chunk['page']} {chunk['text']}]"
    result = client.models.generate_content(contents = [Pdfcontents, user_input] ,model="gemini-3.5-flash-lite", config=types.GenerateContentConfig(system_instruction="you are a personal tutor. Answer the question with maximum precision and only from the provided pdf and cite the page numbers.otherwise say 'I cannot find this in the given document!'",temperature=0.1))
    print(result.text)