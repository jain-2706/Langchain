from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
import os
os.environ["HF_HOME"]="E:/huggingFace"
llm=HuggingFacePipeline.from_model_id(model_id="Qwen/Qwen2.5-0.5B-Instruct",task="text-generation",pipeline_kwargs=dict(temperature=0.7,max_new_tokens=100))
model=ChatHuggingFace(llm=llm)
result=model.invoke("Hi how are you What's the update today in cricket?");
print(result)
                                                                         