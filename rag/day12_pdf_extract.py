from pypdf import PdfReader
import json
pdf = "rag/Fitness_Nutrition_Study_Guide.pdf"
def extract_pdf_pages(pdf):
    reader = PdfReader(pdf)
    pages_data=[]
    for page_num, page in enumerate(reader.pages,start=1):
        text = (page.extract_text() or "").strip()
        if text != "":
            pages_data.append({"page":page_num ,"text": text})
    return pages_data
try:
    pages = (extract_pdf_pages(pdf))
    with open("extracted_pdf_contents.json","w") as f:
        json.dump(pages,f,indent=4)
except FileNotFoundError as e:
    print("The following error occured:",e)