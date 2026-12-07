import json

test_data = [
    {
        "id" : 1,
        "Question" : "How many kilocalories per gram does fat provide?" ,
        "Expected_answer" : "9 kcal per gram (protein and carbohydrate each give 4)",
        "Expected_page" : [4]
    },

    {
        "id" : 2,
        "Question" : "How many calories does total daily energy expenditure have?",
        "Expected_answer" : "It has 4 components",
        "Expected_page" : [3]
    },


    {
        "id" : 3,
        "Question" : "if im dancing for 4 hours then drinking water is good enough right?",
        "Expected_answer" : "Drinking large quantities of plain water can cause hyponatraemia.Electrolytes can help in these situations",
        "Expected_page" : [7]
    },

    {
        "id" : 4,
        "Question" : "how to resistance train and what about cardio? how often to do that? and how many hours of sleep is suggested? im getting an average of 6 hrs per night and i feel fine every morning",
        "Expected_answer" : "Resistance train at least 2 days/week (3x/week full-body for beginners) using compound movements and progressive overload, alongside 150–300 mins of moderate (or 75–150 mins vigorous) aerobic exercise per week. Adults need 7–9 hours of sleep per night; getting less (short sleep) is linked to reduced strength/endurance, higher injury risk, increased hunger hormones, and poorer fat retention even if you feel fine.",
        "Expected_page" : [7,8,9,10]
    },

    {
        "id" : 5,
        "Question" : "What does SSS stand for?",
        "Expected_answer" : "I cannot find this in the provided document !",
        "Expected_page" : []
    }
    ]
with open ("test_questions.json","w") as f:
    json.dump(test_data,f,indent=4)