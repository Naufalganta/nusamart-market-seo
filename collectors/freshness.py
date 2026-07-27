from __future__ import annotations

from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any


def parse_datetime(value: str) -> datetime | None:
    """
    Mengubah beberapa format tanggal menjadi datetime UTC.
    """

    if not value:
        return None

    value = value.strip()

    try:
        parsed = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed.astimezone(timezone.utc)

    except ValueError:
        pass

    try:
        parsed = parsedate_to_datetime(value)

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed.astimezone(timezone.utc)

    except (TypeError, ValueError, OverflowError):
        return None


def calculate_freshness(
    item: dict[str, Any],
    fresh_hours: int = 24,
) -> dict[str, Any]:
    """
    Menambahkan informasi umur dan status freshness ke item.
    """

    now = datetime.now(timezone.utc)

    published_at = parse_datetime(
        str(item.get("published_at", ""))
    )

    retrieved_at = parse_datetime(
        str(item.get("retrieved_at", ""))
    )

    reference_time = published_at or retrieved_at

    enriched_item = dict(item)

    if reference_time is None:
        enriched_item["age_hours"] = None
        enriched_item["freshness_status"] = "unknown"
        enriched_item["is_fresh"] = False

        return enriched_item

    age_seconds = max(
        0,
        (now - reference_time).total_seconds(),
    )

    age_hours = round(age_seconds / 3600, 2)

    if age_hours <= fresh_hours:
        status = "fresh"
    elif age_hours <= 72:
        status = "recent"
    else:
        status = "stale"

    enriched_item["age_hours"] = age_hours
    enriched_item["freshness_status"] = status
    enriched_item["is_fresh"] = status == "fresh"

    return enriched_item


def enrich_with_freshness(
    items: list[dict[str, Any]],
    fresh_hours: int = 24,
) -> list[dict[str, Any]]:
    return [
        calculate_freshness(
            item=item,
            fresh_hours=fresh_hours,
        )
        for item in items
    ]
