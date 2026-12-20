# from langchain_groq import ChatGroq
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class demo(TypedDict):
    name:str
    age:int
    rollno:int
# It does not give error if we give other data type than which we give in the class inheriting TypedDict
# Also we can add more fields and it doesn't give error 
# On hovering it shows the data type which we above mentioned in class 
demoChild:demo={'name':'Raju','age':10,'rollno':20,'sec':'A'}   
print(demoChild) 