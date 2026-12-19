from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
chat_history=[]
model=ChatGroq(model="openai/gpt-oss-120b",temperature=0.7)
while(True):
    user_input=input("You: ")
    chat_history.append(user_input)
    if(user_input=='exit'):
        break
    else:
        result=model.invoke(chat_history)
        print('AI:'+' '+result.content)
        chat_history.append(result.content)
print(chat_history)