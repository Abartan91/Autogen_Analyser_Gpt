from autogen_ext.models.openai import OpenAIChatCompletionClient
import os
from dotenv import load_dotenv
load_dotenv()

def get_model_client():
    return OpenAIChatCompletionClient(
        model="gpt-4o-mini",   # ✅ correct
        api_key=os.getenv("OPENAI_API_KEY")
    )
