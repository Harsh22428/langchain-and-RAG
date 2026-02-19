from langchain_core.messages import AIMessage,HumanMessage,SystemMessage
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

messages=[
    SystemMessage(content="You are a helpful assistant that provides information about the latest research papers in the field of artificial intelligence."),
    HumanMessage(content="What are the latest research papers in the field of artificial intelligence?")
]

result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(result.content)