from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_ollama import ChatOllama


def main() -> None:
    load_dotenv()

    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "qwen2.5:3b"),
        base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://127.0.0.1:11434",
        ),
        temperature=0.2,
    )

    response = llm.invoke(
        "Jawab tepat dengan kalimat: Koneksi Python ke Ollama berhasil."
    )

    print(response.content)


if __name__ == "__main__":
    main()
