from agents import Agent, OpenAIChatCompletionsModel,set_tracing_disabled
from dotenv import load_dotenv
from openai import AsyncOpenAI
import os

set_tracing_disabled(True)


load_dotenv(override=True)

#Set the environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = os.getenv("GEMINI_BASE_URL")
gemini_model_name = os.getenv("GEMINI_MODEL_NAME")

#Create Config
client = AsyncOpenAI(api_key=gemini_api_key, base_url=gemini_base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=str (gemini_model_name))

#Create the agent
Normal_agent:Agent = Agent(
    name="Normal Agent",
    instructions="""
    You are a helpful chatbot agent. You can do anything friendly answering the user's questions.

    """,
    model=model,
)
