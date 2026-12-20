from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-120b",temperature=0.7)
chat_history=[SystemMessage("You are an AI Assistant which has very good knowledge of everything")]
while(True):
    user_input=input("You: ")
    chat_history.append(HumanMessage(user_input))
    if(user_input=='exit'):
        break
    else:
        result=model.invoke(chat_history)
        print('AI:'+' '+result.content)
        chat_history.append(AIMessage(result.content))
print(chat_history)