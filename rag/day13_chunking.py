import json

# # Question 1: Build a sliding window text chunker
def add_metadata_to_chunks():
    all_chunks=[]
    with open("extracted_pdf_contents.json","r") as fp:
        pages_data = json.load(fp)
    for page_item in pages_data:
        page_num = page_item["page"]
        page_text = page_item["text"]
        page_chunk = chunk_text(page_text,chunk_size=500,overlap=100)
        for chunk_idx, chunk_str in enumerate (page_chunk,start=1):
            all_chunks.append({"chunk_id" : f"p{page_num}_c{chunk_idx}", "page" : page_num, "text" : chunk_str})
    return all_chunks

def chunk_text(text, chunk_size = 500, overlap=100):
    chunks = []
    start = 0
    while(start < len(text)):
        chunk = str(text[start: start + chunk_size]).strip()
        chunks.append(chunk)
        start+= chunk_size - overlap
    return chunks

chunks = add_metadata_to_chunks()
with open ("chunks.json","w") as f:
    json.dump(chunks,f,indent=4)

# print(len(chunks))
# print(chunks[1])
# print("\n\n\n")
# print(chunks[2])

# with open("extracted_pdf_contents.json","r") as fp:
#     pages_data = json.load(fp)
# print(chunk_text(pages_data)) //stopping earlier and does not contain all text

# def chunk_text(text, chunk_size = 5, overlap=1):
#     chunks = []
#     start = 0
#     while(start < len(text)): # 4 < len(text); 8 < len(text)
#         chunk = str(text[start: start + chunk_size]).strip() #0+5=5 (hi i) space is stripped, 4:9- 4th space is trimmed (am s); 8:13- sabhy
#         chunks.append(chunk) #['Hi I', 'am s' , 'sabhy']
#         start+= chunk_size - overlap # start = 0+4=4; 4+4=8; 
#     return chunks

# print(chunk_text("Hi I am sabhya and I work at eversana as a data analyst.\n I like to dance and lift weights, I am currently working towards pursuing a masters in the united states of america\n preferably in San Jose State University or New Jeersey Institute of technology."))


# def chunk_pages():
#     all_chunks=[]
#     pages_data = [{"page": 1, "text": "Welcome to this guide", "page" : 2, "text":"This is for rookies", "page" : 3, "text" : "Hope you enjoy!"}]
#     for page_item in pages_data:
#         page_num = page_item["page"] #1
#         page_text = page_item["text"] #welcome
#         page_chunk = chunk_text(page_text)
#         for chunk_idx, chunk_str in enumerate (page_chunk,start=1):
#             all_chunks.append({"chunk_id" : f"p{page_num}_c{chunk_idx}", "page" : page_num, "text" : all_chunks})
#     return all_chunks

# def chunk_text(text, chunk_size=1, overlap=5):
#     chunks = []
#     start = 0
#     while(start < len(text)):
#         chunk = str(text[start: start + chunk_size]).strip()
#         chunks.append(chunk) #['welcome to this guide'] []
#         start+= chunk_size - overlap # start = 5
#     return chunks

# print(chunk_pages())