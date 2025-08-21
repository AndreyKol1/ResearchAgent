import os
from langfuse import Langfuse
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv
from os.path import join, dirname, abspath

PROJECT_ROOT = dirname(dirname(abspath(__file__)))
CONFIG_ENV = join(PROJECT_ROOT, "config", ".env")
env_file = CONFIG_ENV
load_dotenv(env_file)

langfuse_public = os.environ.get("LANGFUSE_PUBLIC_KEY")
langfuse_private = os.environ.get("LANGFUSE_PRIVATE_KEY")

def tracing_setup():
    langfuse = Langfuse(
        public_key=langfuse_public,
        secret_key=langfuse_private,
        host="https://cloud.langfuse.com"
    )
    langfuse_handler = CallbackHandler()
    return langfuse, langfuse_handler
