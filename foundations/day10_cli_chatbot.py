import os
from dotenv import load_dotenv
from google.genai import types
from google import genai
import datetime
from rich.console import Console
from rich.markdown import Markdown

console=Console()

load_dotenv()
if os.getenv("GEMINI_API_KEY") == None:
    print("Error")
else:
    application_key = os.getenv("GEMINI_API_KEY")

chat_history=[]
client = genai.Client(api_key=application_key)

while True:
    ask_user = str(input("Ask Something: "))
    while (not any (char.isalpha() for char in ask_user )):
        ask_user = str(input("Please type a valid question: "))

    if (ask_user.strip().lower() == "exit" or ask_user.strip().lower() == "quit"):
        print("Goodbye!")
        break 

    chat_history.append(types.Content(role="user",parts= [types.Part.from_text(text=ask_user)]))
    # print(chat_history[-6:])

    try:
        with console.status("[bold red]Thining...[/bold red]"):
            result = client.models.generate_content(model = "gemini-3.5-flash-lite",contents=chat_history[-6:],config=types.GenerateContentConfig(system_instruction=f"Today's date is {datetime.date.today()}"))
        console.print(Markdown(result.text))
        chat_history.append(types.Content(role="model",parts=[types.Part.from_text(text=result.text)]))

    except Exception as e:
        print("An Error occured please resolve!",e)
        chat_history.pop()

print("See you again! Have a nice day :)")