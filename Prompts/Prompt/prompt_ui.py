from langchain_huggingface import HuggingFacePipeline,ChatHuggingFace
from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
import streamlit as st
import os
os.environ["HF_HOME"]="E:/huggingFace"
llmi=HuggingFacePipeline.from_model_id(model_id="Qwen/Qwen2.5-0.5B-Instruct",task="text-generation",pipeline_kwargs=dict(temperature=0.7,max_new_tokens=100))
model=ChatHuggingFace(llm=llmi)
st.title("Learning Langchain")
st.write("Yes are you also learning")
paper_input=st.selectbox("Select your favourite meal",[ "Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis" ])
style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 
length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )
templatePrompt=PromptTemplate(template='''Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}  
Explanation Length: {length_input}  
1. Mathematical Details:  
   - Include relevant mathematical equations if present in the paper.  
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.  
2. Analogies:  
   - Use relatable analogies to simplify complex ideas.  
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.  
Ensure the summary is clear, accurate, and aligned with the provided style and length.
"""''',input_variables=['paper_input','style_input','length_input'],validate_template=True)
if(st.button("Summarize")):
    print("Button is clicked")
    prompt=templatePrompt.invoke({"paper_input":paper_input,"style_input":style_input,"length_input":length_input})
    result=model.invoke(prompt)
    st.write(result.content) 
templatePrompt.save("template.json")    
