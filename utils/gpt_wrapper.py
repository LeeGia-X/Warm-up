import openai
import os

def set_openai_api_key():
    openai.api_key = os.getenv('OPENAI_API_KEY')
    if not openai.api_key:
        raise ValueError("OPENAI_API_KEY not set in environment variables.")   
