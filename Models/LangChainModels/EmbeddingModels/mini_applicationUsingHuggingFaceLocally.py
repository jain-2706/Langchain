from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np  
import os
os.environ["HF_HOME"]="E:/huggingFace"
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents=[
           "Virat is the worst player in the world",
           "Ms Dhoni is the best wicketkeeper in the world",
           "Rohit is the best six hitter in the world",
           "Virat is better than Rohit in the world",
           "Virat base price is 11 crore and Rohit base price is 11 Crore"
        ]
query="Virat is the best player in the world"
doc_embeddings=embeddings.embed_documents(documents)
query_embedding=embeddings.embed_query(query)
similarity=cosine_similarity([query_embedding],doc_embeddings)[0]
print(similarity)
index,score=sorted(list(enumerate(similarity)),key=lambda x:x[1])[-1];
print(query)
print(documents[index])
print(" Similarity score is ",score)