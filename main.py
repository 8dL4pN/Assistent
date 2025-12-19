import os
from dotenv import load_dotenv
import chainlit as cl
import requests

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

model_name = "mistralai/Mistral-7B-Instruct-v0.2"

headers = {
    
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}",
    "HTTP-Referer": "http://localhost:8000"
}

@cl.on_chat_start
async def start():
    cl.user_session.set("history", [])
    await cl.Message(content="Welcome to the Chatbot").send()

@cl.on_message
async def on_message(message: cl.Message):
    history = cl.user_session.get("history")

    history.append({
        "role": "user",
        "content": message.content
    })

    payload = {
        "model": model_name,
        "messages": history
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload
    )

    data = response.json()
    bot_msg = data["choices"][0]["message"]["content"]

    history.append({
        "role": "assistant",
        "content": bot_msg
    })

    await cl.Message(content=bot_msg).send()
