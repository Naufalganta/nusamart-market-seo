from __future__ import annotations

import hashlib
import os
from typing import Any

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from rag.embedding import embed_text, embed_texts


load_dotenv()

QDRANT_URL = os.getenv(
    "QDRANT_URL",
    "",
).strip()

QDRANT_API_KEY = os.getenv(
    "QDRANT_API_KEY",
    "",
).strip()

COLLECTION_NAME = os.getenv(
    "QDRANT_COLLECTION",
    "realtime_market_data",
).strip()

VECTOR_SIZE = 384


def get_qdrant_client() -> QdrantClient:
    """
    Membuka koneksi ke Qdrant Cloud.
    """

    if not QDRANT_URL:
        raise ValueError(
            "QDRANT_URL belum tersedia di file .env."
        )

    if not QDRANT_API_KEY:
        raise ValueError(
            "QDRANT_API_KEY belum tersedia di file .env."
        )

    return QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        timeout=60,
    )


def ensure_collection(
    client: QdrantClient,
) -> None:
    """
    Membuat collection jika belum tersedia.
    """

    collections = client.get_collections().collections

    collection_names = {
        collection.name
        for collection in collections
    }

    if COLLECTION_NAME not in collection_names:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=VECTOR_SIZE,
                distance=Distance.COSINE,
            ),
        )


def reset_collection() -> None:
    """
    Menghapus collection lama lalu membuat collection baru.
    """

    client = get_qdrant_client()

    collections = client.get_collections().collections

    collection_names = {
        collection.name
        for collection in collections
    }

    if COLLECTION_NAME in collection_names:
        client.delete_collection(
            collection_name=COLLECTION_NAME,
        )

    ensure_collection(client)


def create_point_id(
    value: str,
) -> int:
    """
    Membuat ID angka yang stabil dari sebuah string.
    """

    digest = hashlib.sha256(
        value.encode("utf-8")
    ).hexdigest()

    return int(
        digest[:15],
        16,
    )


def store_items(
    items: list[dict[str, Any]],
) -> int:
    """
    Membuat embedding dan menyimpan data ke Qdrant Cloud.
    """

    if not items:
        return 0

    client = get_qdrant_client()
    ensure_collection(client)

    valid_items: list[dict[str, Any]] = []
    texts: list[str] = []
    contents: list[str] = []

    for item in items:
        title = str(
            item.get("title")
            or ""
        ).strip()

        content = str(
            item.get("description")
            or item.get("summary")
            or item.get("snippet")
            or item.get("text")
            or item.get("content")
            or ""
        ).strip()

        if not title and not content:
            continue

        if not content or content == title:
            content = (
                "Isi artikel tidak tersedia pada Google News RSS. "
                "Data hanya berupa judul berita."
            )

        document_text = "\n".join(
            [
                f"Judul: {title}",
                f"Isi: {content}",
            ]
        ).strip()

        stored_item = dict(item)
        stored_item["title"] = title
        stored_item["content"] = content

        valid_items.append(
            stored_item
        )

        texts.append(
            document_text
        )

        contents.append(
            content
        )

    if not valid_items:
        return 0

    vectors = embed_texts(
        texts
    )

    points: list[PointStruct] = []

    for item, document_text, content, vector in zip(
        valid_items,
        texts,
        contents,
        vectors,
        strict=True,
    ):
        source_id = str(
            item.get("id")
            or item.get("url")
            or document_text
        )

        payload = dict(
            item
        )

        payload["content"] = content
        payload["embedding_text"] = document_text

        points.append(
            PointStruct(
                id=create_point_id(
                    source_id
                ),
                vector=vector,
                payload=payload,
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True,
    )

    return len(
        points
    )


def search_similar(
    query: str,
    limit: int = 5,
) -> list[dict[str, Any]]:
    """
    Mencari data yang maknanya mirip dengan query.
    """

    query = query.strip()

    if not query:
        raise ValueError(
            "Query pencarian tidak boleh kosong."
        )

    client = get_qdrant_client()
    ensure_collection(client)

    query_vector = embed_text(
        query
    )

    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    results: list[dict[str, Any]] = []

    for point in response.points:
        results.append(
            {
                "score": round(
                    float(
                        point.score
                    ),
                    4,
                ),
                "payload": (
                    point.payload
                    or {}
                ),
            }
        )

    return results