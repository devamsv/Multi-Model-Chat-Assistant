from __future__ import annotations

import os
from typing import Dict, List

from dotenv import load_dotenv
import google.generativeai as genai
from groq import Groq
from openai import OpenAI

load_dotenv()

Message = Dict[str, str]

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def openai_chat(model: str, messages: List[Message]) -> str:
    """Call the OpenAI chat completion API."""

    response = openai_client.chat.completions.create(
        model=model,
        messages=messages,
    )
    return response.choices[0].message.content or ""


def groq_chat(model: str, messages: List[Message]) -> str:
    """Call the Groq chat completion API."""

    response = groq_client.chat.completions.create(
        model=model,
        messages=messages,
    )
    return response.choices[0].message.content or ""


def gemini_chat(model: str, messages: List[Message]) -> str:
    """Call the Gemini API using a simple role-prefixed text prompt."""

    chat = genai.GenerativeModel(model)

    prompt = ""
    for message in messages:
        role = message.get("role", "user")
        content = message.get("content", "")
        prompt += f"{role}: {content}\n"

    response = chat.generate_content(prompt)

    return getattr(response, "text", "")