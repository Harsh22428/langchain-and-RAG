from langchain_openai import OpenAI
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
    
load_dotenv()

llm=GoogleGenerativeAI(model='gemini-2.5-flash')

result=llm.invoke("What is capital of India")
print(result)