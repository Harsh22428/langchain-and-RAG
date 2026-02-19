from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
import os
os.environ['HF-HOME']='D:/huggingface_cache'

llm=HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-1.5B-Instruct",
    task="text-generation",
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=150
    )
    
)
model=ChatHuggingFace(llm=llm)
result=model.invoke("Who is Prime Minister of India?")
print(result.content)