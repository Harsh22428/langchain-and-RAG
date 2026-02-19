from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-1.5B-Instruct",
    task="text-generation"
)
model=ChatHuggingFace(llm=llm,temperature=0.7,max_tokens=150)
result=model.invoke("Explain the theory of relativity in simple terms.")
print(result.content)