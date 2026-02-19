from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder


# chat template
chat_template=ChatPromptTemplate([
    ('system',"You are a helpful cusotmer support assistant"),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])
chat_history=[]
# laod chat history
with open("Langchain_prompts/chat_history.txt") as f:
    chat_history.extend(f.readlines())

print(chat_history)    

# create prompt

prompt=chat_template.invoke({'chat_history':chat_history,'query':"where is my refeund"})
print(prompt)