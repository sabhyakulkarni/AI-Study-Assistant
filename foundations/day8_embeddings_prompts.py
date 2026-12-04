# Challenge 1: Build a Grounded Prompt Assembler Function
def build_study_prompt(question, context_chunk, page_num):
    reply = str(f''' You are a study assistant, answer only using the context below. Cite the page number. If answer is not in the context say I cannot find this.\n {context_chunk} [page {page_num}] \n [user_question]: {question}''')
    return reply

# print(build_study_prompt("What is RAG?", "(RAG) is an AI technique that connects a (LLM) to external data sources so it can look up relevant information before writing an answer.", 3))


# Challenge 2: Spot the "High Similarity, False Fact" Trap (Mini Logic Check)
retrieved_chunks = [
    {"page": 1, "similarity": 0.91, "text": "Java requires explicit variable type declarations before compiling."},
    {"page": 4, "similarity": 0.89, "text": "Python does not require explicit variable type declarations; types are inferred at runtime."},
    {"page": 9, "similarity": 0.42, "text": "Lists in Python are mutable sequences."}
]
# for i in retrieved_chunks:
    # if i["similarity"] >= 0.75:
        # print(f''' [page {i["page"]}], (score {i["similarity"]}), <{i["text"]}> ''')

# Challenge 3: Upgrade build_study_prompt for Multiple Chunks
def build_study_prompts(user_question, chunk):
    l1=[]
    for i in chunk:
        l1.append(i)
        info = (f''' {user_question}, {l1}''')
    return (info)

rule="You are a study assistant, answer only using the context below. Cite the page number. If answer is not in the context say I cannot find this."
chunk = [{"text" : "RAG is Retrieval Augmented Generation", "page" : 10}, {"text" : "RAG is a technique thatt connects LLM to an external source so it can look up relevant info","page":20}]
# print(rule,"\n",build_study_prompts("what is rag?",chunk))

# Challenge 4: Build a Simple Keyword-Overlap Similarity Scorer
def word_overlap_score(text1, text2):
    text1 = text1.lower()
    text2 = text2.lower()
    setA = set(text1.split())
    setB = set(text2.split())
    shared_words = setA.intersection(setB)
    unique_words = setA.union(setB)
    score = len(shared_words)/len(unique_words)
    print("Score:", round(score,2))

question = "when is the python exam"
chunk_a = "the python exam is on monday"
chunk_b = "python is a great language"
word_overlap_score(question,chunk_a)
# word_overlap_score(question,chunk_b)
