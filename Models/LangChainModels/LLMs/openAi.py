from langchain_openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
llm=OpenAI(model='gpt-6-luna')
result=llm.invoke("Write a most comedy joke in english language which after reading everyone laughing from child to old age");
print(result)