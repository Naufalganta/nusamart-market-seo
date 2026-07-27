from agents.research_agent import research_agent
from graph.state import ResearchState


def main() -> None:
    initial_state: ResearchState = {
        "query": "peluang pasar dan ekspor kopi Indonesia",
        "target_audience": "pelaku UMKM kopi",
        "content_goal": "artikel edukasi SEO",
        "status": "started",
    }

    result = research_agent(initial_state)

    print("Agent  :", result["current_agent"])
    print("Status :", result["status"])

    print()
    print("=== RINGKASAN RISET ===")
    print(result["research_summary"])

    print()
    print(
        "Jumlah sumber:",
        len(result["retrieved_context"]),
    )

    print()
    print("=== DATA SUMBER DARI QDRANT ===")

    for index, item in enumerate(
        result.get("retrieved_context", []),
        start=1,
    ):
        payload = item.get("payload", {})

        print()
        print(f"Sumber {index}")
        print("Judul       :", payload.get("title"))
        print("Content     :", payload.get("content"))
        print("Summary     :", payload.get("summary"))
        print("Snippet     :", payload.get("snippet"))
        print("Description :", payload.get("description"))
        print("Text        :", payload.get("text"))
        print("URL         :", payload.get("url"))


if __name__ == "__main__":
    main()