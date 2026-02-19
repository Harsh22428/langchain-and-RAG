from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

# chat_template=ChatPromptTemplate([
#     SystemMessage(content="You are a helpful {domain} expert"),
#     HumanMessage(content="Explain me in simple terms ,what is {topic}")
# ])   this is how we can create a chat template with multiple messages and placeholders but this is not good


# chatpromptTemplate is used for multiple messages
chat_template=ChatPromptTemplate([
    ('system',"You are a helpful {domain} expert"),
    ('human',"Explain me in simple terms, what is {topic}")
])
prompt=chat_template.invoke({'domain':"cricket",'topic':"LBW"})
print(prompt)