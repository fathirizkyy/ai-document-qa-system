from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def create_llm():
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY is not set in environment variables.")
    llm=ChatOpenAI(
        model="meta-llama/llama-3.2-3b-instruct:free",
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.2
        )
    return llm
