from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()
# llm=HuggingFaceEndpoint(repo_id="TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T",task="text-generation")
llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-4B-Instruct-2507",
    task="text-generation",
    max_new_tokens=100
)

model=ChatHuggingFace(llm=llm)
result=model.invoke("What is the capital of France?");
print(result)