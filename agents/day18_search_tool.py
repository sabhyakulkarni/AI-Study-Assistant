from ddgs import DDGS

def search(query, max_results = 3):
    try:
        raw_output = DDGS().text(query,max_results=max_results)
        cleaned_results = []
        for i in raw_output:
            d = {"title":i.get('title',''),"url":i.get('href',''),"snippet":i.get('body','')}
            cleaned_results.append(d)
    except Exception as e:
        return "The following error occured! Please resolve",e
    return cleaned_results

print(search("how effective is lhr?"))