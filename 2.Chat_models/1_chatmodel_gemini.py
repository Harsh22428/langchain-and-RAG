from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()


llm=ChatGoogleGenerativeAI(model='gemini-2.5-flash',temperature=1.2,max_tokens=100)
result=llm.invoke("Write a poem on nature")
print(result.content)