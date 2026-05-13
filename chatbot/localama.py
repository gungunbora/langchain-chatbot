from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os 

#prompt template 

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","you are helpful assistant .Please response to the user queries"),
        ("user","Question:{question}")
    ]
)

st.title("Langchain chatbot with OLLAMA")
input_text = st.text_input("Search the topic u want")

#calling Ollama LLMS

llm = Ollama(model='llama2')
output_parser = StrOutputParser()
chain= prompt | llm | output_parser


if input_text:
    st.write(chain.invoke({"question": input_text}))