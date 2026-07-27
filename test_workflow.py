from __future__ import annotations

from graph.state import ResearchState
from graph.workflow import research_workflow


def main() -> None:
    initial_state: ResearchState = {
        "query": "peluang pasar dan ekspor kopi Indonesia",
        "target_audience": "pelaku UMKM kopi",
        "content_goal": (
            "artikel edukasi SEO tentang peluang pasar, tantangan, "
            "dan strategi ekspor kopi Indonesia"
        ),
        "status": "workflow_started",
    }

    print("=== MEMULAI WORKFLOW MULTI-AGENT ===")
    print("Query           :", initial_state["query"])
    print("Target audiens  :", initial_state["target_audience"])
    print("Tujuan konten   :", initial_state["content_goal"])
    print()

    try:
        result: ResearchState = dict(initial_state)

        for event in research_workflow.stream(
            initial_state,
            config={
                "recursion_limit": 20,
            },
            stream_mode="updates",
        ):
            for node_name, update in event.items():
                print(f"[SELESAI] {node_name}")

                if isinstance(update, dict):
                    result.update(update)
                    
    except Exception as error:
        print("=== WORKFLOW GAGAL ===")
        print(f"{type(error).__name__}: {error}")
        raise

    print()
    print("=== WORKFLOW SELESAI ===")
    print("Agent terakhir :", result.get("current_agent", "-"))
    print("Status         :", result.get("status", "-"))
    print("Review         :", result.get("review_result", "-"))

    print()
    print("=== RINGKASAN RISET ===")
    print(result.get("research_summary", "Tidak tersedia."))

    print()
    print("=== ANALISIS PASAR ===")
    print(result.get("market_analysis", "Tidak tersedia."))

    print()
    print("=== STRATEGI SEO ===")
    print(result.get("seo_strategy", "Tidak tersedia."))

    print()
    print("=== DRAF KONTEN ===")
    print(result.get("content_draft", "Tidak tersedia."))

    print()
    print("=== KONTEN FINAL ===")
    print(result.get("final_content", "Tidak tersedia."))


if __name__ == "__main__":
    main()