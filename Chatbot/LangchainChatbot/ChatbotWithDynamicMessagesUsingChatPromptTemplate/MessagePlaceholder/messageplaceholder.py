from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-120b",temperature=0.7)
template=ChatPromptTemplate([('system','You are a helpful customer support agent'),
                            MessagesPlaceholder(variable_name='chat_history'),
                            ('human','{query}')])
chat_history=[]
chat_history.append(HumanMessage(content="I want to request a refund for my order #12345."))
chat_history.append(AIMessage("Your refund request for order #12345 has been initiated. It will be processed in 3-5 business days."))
prompt=template.invoke({'query':"Where is my refund",'chat_history':chat_history})
result=model.invoke(prompt)
print(result.content)