from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()


def get_llm(
    temperature: float = 0.2,
    num_predict: int = 400,
) -> ChatGroq:
    api_key = os.getenv(
        "GROQ_API_KEY",
    )

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY belum tersedia di file .env."
        )

    return ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",
        temperature=temperature,
        max_tokens=num_predict,
    )
