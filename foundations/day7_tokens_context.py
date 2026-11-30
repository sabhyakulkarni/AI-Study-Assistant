# Challenge 1: Rough Token Estimator

def estimate_tokens(text):
    print("Estimated tokens in this request: ",len(text)/4)
# estimate_tokens("Hi, can you explain RAG to me")

# Challenge 2: Sliding-Window Chat History Trimmer (Real Chatbot Pattern!)

def trim_history(history,max_recent = 4):
    return ([history[0]] + history[-max_recent:])

chat_history = [
    {"role": "system", "content": "You are a helpful AI study assistant."},
    {"role": "user", "content": "Msg 1"},
    {"role": "assistant", "content": "Reply 1"},
    {"role": "user", "content": "Msg 2"},
    {"role": "assistant", "content": "Reply 2"},
    {"role": "user", "content": "Msg 3"},
    {"role": "assistant", "content": "Reply 3"},
]
print(trim_history(chat_history))