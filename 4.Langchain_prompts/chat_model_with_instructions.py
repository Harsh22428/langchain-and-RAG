from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st
model=GoogleGenerativeAI(model='gemini-2.5-flash')
st.header("Research Tool")

paper_input=st.selectbox("Select Research Paper Name",["Attenation Is All you Need","BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners","Diffusion Models Beat GANS on Image Synthesis"])

style_input=st.selectbox("Select Explanation Style",["Beginner-Friendly","Technical","Code-Oriented","Mathematical" ])

length_input=st.selectbox("Select Explanations Length",["Short (1-2 Paragraphs)","Medium (3-5 Paragraphs)","Long (deatail Explanations)"])

# template=PromptTemplate(
#     template=""" Please summarize the research paper titled "{paper_input}" with the following
# specifications:
# Explanation Style: {style_input}
# Explanation Length: {length_input}
# 1. Mathematical Details:
# - Include relevant mathematical equations if present in the paper.
# - Explain the mathematical concepts using simple, intuitive code snippets
# where applicable.
# 2. Analogies:
# - Use relatable analogies to simplify complex ideas.
# If certain information is not available in the paper, respond with: "Insufficient
# information available" instead of guessing.
# Ensure the summary is clear, accurate, and aligned with the provided style and
# length.
# """,
# input_variables=["paper_input","style_input","length_input"]
# )

# now we are using the saved template instead of creating a new one
template=load_prompt('Langchain_prompts/template.json')
#fill the placeholders with the user inputs

# prompt = template.invoke({
#     'paper_input':paper_input,
#     'style_input':style_input,
#     'length_input':length_input
# })
if st.button('Summarize'):
    chain=template | model
    result=chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result)