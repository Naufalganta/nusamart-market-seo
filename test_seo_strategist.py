from agents.market_analyst import market_analyst_agent
from agents.research_agent import research_agent
from agents.seo_strategist import seo_strategist_agent
from graph.state import ResearchState


def main() -> None:
    initial_state: ResearchState = {
        "query": "peluang pasar dan ekspor kopi Indonesia",
        "target_audience": "pelaku UMKM kopi",
        "content_goal": "artikel edukasi SEO",
        "status": "started",
    }

    research_result = research_agent(initial_state)

    research_state: ResearchState = {
        **initial_state,
        **research_result,
    }

    analyst_result = market_analyst_agent(
        research_state
    )

    analyst_state: ResearchState = {
        **research_state,
        **analyst_result,
    }

    seo_result = seo_strategist_agent(
        analyst_state
    )

    print("Agent  :", seo_result["current_agent"])
    print("Status :", seo_result["status"])

    print()
    print("=== STRATEGI SEO ===")
    print(seo_result["seo_strategy"])


if __name__ == "__main__":
    main()