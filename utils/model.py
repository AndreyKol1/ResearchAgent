import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from os.path import join, dirname, abspath

PROJECT_ROOT = dirname(dirname(abspath(__file__)))
CONFIG_ENV = join(PROJECT_ROOT, "config", ".env")
env_file = CONFIG_ENV
load_dotenv(env_file)

gemini_api_key = os.environ.get("GOOGLE_API_KEY")

def initialize_llm():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        google_api_key=gemini_api_key
    )
    return llm