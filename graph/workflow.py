from __future__ import annotations

from langgraph.graph import END, StateGraph

from agents.content_writer import content_writer_agent
from agents.market_analyst import market_analyst_agent
from agents.research_agent import research_agent
from agents.reviewer import reviewer_agent
from agents.seo_strategist import seo_strategist_agent
from graph.state import ResearchState


def build_workflow():
    workflow = StateGraph(ResearchState)

    workflow.add_node(
        "research_agent",
        research_agent,
    )

    workflow.add_node(
        "market_analyst_agent",
        market_analyst_agent,
    )

    workflow.add_node(
        "seo_strategist_agent",
        seo_strategist_agent,
    )

    workflow.add_node(
        "content_writer_agent",
        content_writer_agent,
    )

    workflow.add_node(
        "reviewer_agent",
        reviewer_agent,
    )

    workflow.set_entry_point(
        "research_agent",
    )

    workflow.add_edge(
        "research_agent",
        "market_analyst_agent",
    )

    workflow.add_edge(
        "market_analyst_agent",
        "seo_strategist_agent",
    )

    workflow.add_edge(
        "seo_strategist_agent",
        "content_writer_agent",
    )

    workflow.add_edge(
        "content_writer_agent",
        "reviewer_agent",
    )

    workflow.add_edge(
        "reviewer_agent",
        END,
    )

    return workflow.compile()


research_workflow = build_workflow()