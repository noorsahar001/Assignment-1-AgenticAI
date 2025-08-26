import chainlit as cl
from main import Normal_agent
from agents import Runner



#Run the agent cammand 
# chainlit run chatbot.py -w

@cl.on_message
async def main(message: cl.Message):
    prompt = message.content
    result = await Runner.run(Normal_agent, prompt)
    await cl.Message(content=f"Ai-reponse: {result.final_output}").send()