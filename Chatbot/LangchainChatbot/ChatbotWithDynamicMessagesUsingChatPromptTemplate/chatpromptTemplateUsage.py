from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-120b",temperature=0.7)
template=ChatPromptTemplate([('system','You are a Software {domain} with {no} years of experience'),
                             ('human','Tell me about {definition}')])
prompt=template.invoke({'domain':'Developer','no':5,'definition':'Development'})
result=model.invoke(prompt)
print(result.content)