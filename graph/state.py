from __future__ import annotations

from typing import Any, TypedDict



class ResearchState(TypedDict, total=False):
    query: str
    target_audience: str
    content_goal: str

    retrieved_context: list[dict[str, Any]]
    research_summary: str

    market_analysis: str
    seo_strategy: str
    content_draft: str
    review_result: str
    final_content: str

    current_agent: str
    status: str