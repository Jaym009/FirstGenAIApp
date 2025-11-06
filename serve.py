import os
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(api_key=groq_api_key, model="llama-3.1-8b-instant")

prompt_template = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("You are a helpful assistant that translates English to {language}."),
    HumanMessagePromptTemplate.from_template("Translate the following English text to: '{text}'"),
])

parser = StrOutputParser()

chain = prompt_template|model|parser

app = FastAPI(title="Langchain Server", version="1.0", description="A simple api server using langchain runnable interfaces")

## App definition
add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)