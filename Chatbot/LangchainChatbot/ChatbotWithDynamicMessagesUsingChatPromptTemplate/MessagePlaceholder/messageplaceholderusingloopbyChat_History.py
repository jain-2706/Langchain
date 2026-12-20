from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-120b",temperature=0.7)
chat_history=[]
template=ChatPromptTemplate([('system','You are a helpful AI Assistant'),
                    MessagesPlaceholder('chat_history'),
                 
                 ]
                )
while(True):
    user_input=input('You: ')
    if(user_input=='exit'):
        break
    else:
        chat_history.append(HumanMessage(user_input))
        prompt=template.invoke({'chat_history':chat_history})
        result=model.invoke(prompt)
        print('AI: '+result.content)
        chat_history.append(AIMessage(result.content))