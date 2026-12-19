# from langchain_openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
# llm=OpenAI(model='gpt-3.5-turbo-instruct')
# result=llm.invoke("Write a most comedy joke in english language which after reading everyone laughing from child to old age");
# print(result)
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

result = llm.invoke("What is AI?")
print(result.content)