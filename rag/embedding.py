from __future__ import annotations

from functools import lru_cache

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


@lru_cache(maxsize=1)
def get_embedding_model() -> SentenceTransformer:
    """
    Memuat model embedding multilingual satu kali.
    """

    return SentenceTransformer(MODEL_NAME)


def embed_text(text: str) -> list[float]:
    """
    Mengubah satu teks menjadi vektor embedding.
    """

    text = text.strip()

    if not text:
        raise ValueError("Teks untuk embedding tidak boleh kosong.")

    model = get_embedding_model()

    vector = model.encode(
        text,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    return vector.tolist()


def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Mengubah beberapa teks menjadi kumpulan vektor.
    """

    clean_texts = [
        text.strip()
        for text in texts
        if text and text.strip()
    ]

    if not clean_texts:
        return []

    model = get_embedding_model()

    vectors = model.encode(
        clean_texts,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    return vectors.tolist()
