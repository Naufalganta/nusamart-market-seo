from __future__ import annotations

from html import escape
from textwrap import dedent
from typing import Any

import streamlit as st

from graph.state import ResearchState
from graph.workflow import research_workflow
from services.realtime_ingestion import refresh_realtime_data


# =========================================================
# KONFIGURASI HALAMAN
# =========================================================

st.set_page_config(
    page_title="NusaMart AI Market & SEO",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>
    /* ===== GLOBAL ===== */

    .stApp {
        background:
            radial-gradient(
                circle at 10% 10%,
                rgba(59, 130, 246, 0.16),
                transparent 30%
            ),
            radial-gradient(
                circle at 90% 5%,
                rgba(168, 85, 247, 0.14),
                transparent 28%
            ),
            radial-gradient(
                circle at 70% 90%,
                rgba(6, 182, 212, 0.10),
                transparent 30%
            ),
            #07111f;
    }

    .block-container {
        max-width: 1500px;
        padding-top: 1.5rem;
        padding-bottom: 4rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    /* ===== SIDEBAR ===== */

    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                rgba(15, 23, 42, 0.98),
                rgba(7, 17, 31, 0.98)
            );
        border-right: 1px solid rgba(148, 163, 184, 0.14);
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 1.2rem;
    }

    .sidebar-brand {
        padding: 1.1rem;
        border-radius: 18px;
        background:
            linear-gradient(
                135deg,
                rgba(37, 99, 235, 0.22),
                rgba(124, 58, 237, 0.20)
            );
        border: 1px solid rgba(96, 165, 250, 0.24);
        margin-bottom: 1rem;
        box-shadow:
            0 18px 45px rgba(0, 0, 0, 0.22);
    }

    .sidebar-brand-title {
        font-size: 1.08rem;
        font-weight: 800;
        color: #f8fafc;
        margin-bottom: 0.35rem;
    }

    .sidebar-brand-subtitle {
        font-size: 0.83rem;
        line-height: 1.55;
        color: #cbd5e1;
    }

    .sidebar-section-title {
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #94a3b8;
        margin-top: 1.4rem;
        margin-bottom: 0.7rem;
    }

    .workflow-item {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.72rem 0.8rem;
        margin-bottom: 0.5rem;
        border-radius: 13px;
        background: rgba(30, 41, 59, 0.60);
        border: 1px solid rgba(148, 163, 184, 0.10);
    }

    .workflow-number {
        width: 30px;
        height: 30px;
        min-width: 30px;
        border-radius: 9px;
        display: flex;
        justify-content: center;
        align-items: center;
        font-weight: 800;
        font-size: 0.80rem;
        color: white;
        background:
            linear-gradient(
                135deg,
                #2563eb,
                #7c3aed
            );
        box-shadow:
            0 8px 20px rgba(37, 99, 235, 0.25);
    }

    .workflow-name {
        font-size: 0.88rem;
        font-weight: 650;
        color: #e2e8f0;
    }

    .safe-mode-card {
        padding: 1rem;
        border-radius: 15px;
        background: rgba(16, 185, 129, 0.08);
        border: 1px solid rgba(52, 211, 153, 0.22);
        color: #d1fae5;
        font-size: 0.84rem;
        line-height: 1.6;
        margin-top: 1rem;
    }

    /* ===== HERO ===== */

    .hero {
        position: relative;
        overflow: hidden;
        border-radius: 28px;
        padding: 2.3rem 2.4rem;
        margin-bottom: 1.4rem;
        background:
            linear-gradient(
                135deg,
                rgba(37, 99, 235, 0.30),
                rgba(124, 58, 237, 0.25),
                rgba(8, 145, 178, 0.20)
            );
        border: 1px solid rgba(147, 197, 253, 0.22);
        box-shadow:
            0 28px 80px rgba(0, 0, 0, 0.28);
    }

    .hero::before {
        content: "";
        position: absolute;
        width: 320px;
        height: 320px;
        border-radius: 50%;
        top: -180px;
        right: -100px;
        background: rgba(255, 255, 255, 0.10);
        filter: blur(2px);
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 220px;
        height: 220px;
        border-radius: 50%;
        bottom: -160px;
        left: 30%;
        background: rgba(34, 211, 238, 0.10);
    }

    .hero-badge {
        position: relative;
        z-index: 2;
        display: inline-block;
        padding: 0.45rem 0.85rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 750;
        letter-spacing: 0.04em;
        color: #dbeafe;
        background: rgba(15, 23, 42, 0.45);
        border: 1px solid rgba(191, 219, 254, 0.20);
        margin-bottom: 1rem;
    }

    .hero-title {
        position: relative;
        z-index: 2;
        font-size: clamp(2rem, 4vw, 3.6rem);
        line-height: 1.05;
        font-weight: 900;
        letter-spacing: -0.04em;
        color: #f8fafc;
        max-width: 950px;
        margin-bottom: 1rem;
    }

    .hero-gradient-text {
        background:
            linear-gradient(
                90deg,
                #93c5fd,
                #c4b5fd,
                #67e8f9
            );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .hero-description {
        position: relative;
        z-index: 2;
        color: #dbeafe;
        font-size: 1rem;
        line-height: 1.75;
        max-width: 880px;
        margin-bottom: 1.2rem;
    }

    .hero-tags {
        position: relative;
        z-index: 2;
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
    }

    .hero-tag {
        padding: 0.42rem 0.75rem;
        border-radius: 999px;
        font-size: 0.77rem;
        font-weight: 650;
        color: #e2e8f0;
        background: rgba(15, 23, 42, 0.38);
        border: 1px solid rgba(226, 232, 240, 0.12);
    }

    /* ===== FEATURE CARDS ===== */

    .feature-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.85rem;
        margin-bottom: 1.4rem;
    }

    .feature-card {
        padding: 1rem 1.05rem;
        border-radius: 17px;
        background: rgba(15, 23, 42, 0.74);
        border: 1px solid rgba(148, 163, 184, 0.12);
        box-shadow:
            0 14px 35px rgba(0, 0, 0, 0.16);
        transition:
            transform 0.2s ease,
            border-color 0.2s ease;
    }

    .feature-card:hover {
        transform: translateY(-3px);
        border-color: rgba(96, 165, 250, 0.35);
    }

    .feature-icon {
        font-size: 1.45rem;
        margin-bottom: 0.65rem;
    }

    .feature-title {
        font-size: 0.96rem;
        font-weight: 800;
        color: #f1f5f9;
        margin-bottom: 0.3rem;
    }

    .feature-desc {
        font-size: 0.79rem;
        line-height: 1.5;
        color: #94a3b8;
    }

    /* ===== FORM ===== */

    div[data-testid="stForm"] {
        padding: 1.35rem;
        border-radius: 22px;
        background: rgba(15, 23, 42, 0.76);
        border: 1px solid rgba(148, 163, 184, 0.14);
        box-shadow:
            0 22px 55px rgba(0, 0, 0, 0.20);
    }

    .form-header {
        margin-bottom: 1rem;
    }

    .form-title {
        font-size: 1.25rem;
        font-weight: 850;
        color: #f8fafc;
        margin-bottom: 0.2rem;
    }

    .form-subtitle {
        font-size: 0.86rem;
        color: #94a3b8;
    }

    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div {
        background: rgba(15, 23, 42, 0.72);
        border-color: rgba(148, 163, 184, 0.18);
        border-radius: 12px;
    }

    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea {
        color: #f8fafc;
    }

    div[data-testid="stFormSubmitButton"] button {
        min-height: 3rem;
        border: 0;
        border-radius: 13px;
        font-size: 0.95rem;
        font-weight: 800;
        background:
            linear-gradient(
                90deg,
                #2563eb,
                #7c3aed,
                #0891b2
            );
        color: white;
        box-shadow:
            0 14px 30px rgba(37, 99, 235, 0.30);
        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease;
    }

    div[data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px);
        box-shadow:
            0 18px 38px rgba(124, 58, 237, 0.36);
    }

    /* ===== METRICS ===== */

    div[data-testid="stMetric"] {
        border-radius: 18px;
        padding: 1rem 1.1rem;
        background:
            linear-gradient(
                145deg,
                rgba(15, 23, 42, 0.90),
                rgba(30, 41, 59, 0.78)
            );
        border: 1px solid rgba(148, 163, 184, 0.14);
        box-shadow:
            0 16px 35px rgba(0, 0, 0, 0.16);
    }

    div[data-testid="stMetricLabel"] {
        color: #94a3b8;
    }

    div[data-testid="stMetricValue"] {
        color: #f8fafc;
        font-size: 1.08rem;
    }

    /* ===== TABS ===== */

    div[data-baseweb="tab-list"] {
        gap: 0.35rem;
        padding: 0.4rem;
        border-radius: 15px;
        background: rgba(15, 23, 42, 0.62);
        border: 1px solid rgba(148, 163, 184, 0.10);
    }

    button[data-baseweb="tab"] {
        border-radius: 11px;
        padding-left: 0.85rem;
        padding-right: 0.85rem;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background:
            linear-gradient(
                90deg,
                rgba(37, 99, 235, 0.30),
                rgba(124, 58, 237, 0.28)
            );
    }

    /* ===== RESULT PANEL ===== */

    .result-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: 1rem 1.1rem;
        border-radius: 16px;
        margin-bottom: 1rem;
        background: rgba(15, 23, 42, 0.70);
        border: 1px solid rgba(148, 163, 184, 0.12);
    }

    .result-title {
        font-size: 1.15rem;
        font-weight: 850;
        color: #f8fafc;
    }

    .result-badge {
        padding: 0.4rem 0.7rem;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 800;
        color: #a7f3d0;
        background: rgba(16, 185, 129, 0.10);
        border: 1px solid rgba(52, 211, 153, 0.22);
    }

    /* ===== DOWNLOAD BUTTON ===== */

    div[data-testid="stDownloadButton"] button {
        width: 100%;
        min-height: 2.8rem;
        border-radius: 12px;
        font-weight: 750;
        border: 1px solid rgba(96, 165, 250, 0.24);
        background: rgba(37, 99, 235, 0.12);
    }

    /* ===== EXPANDERS ===== */

    details {
        border-radius: 14px !important;
        background: rgba(15, 23, 42, 0.68) !important;
        border: 1px solid rgba(148, 163, 184, 0.12) !important;
        margin-bottom: 0.7rem;
    }

    /* ===== FOOTER ===== */

    .custom-footer {
        margin-top: 2rem;
        padding: 1.15rem;
        border-radius: 17px;
        text-align: center;
        color: #64748b;
        font-size: 0.80rem;
        background: rgba(15, 23, 42, 0.42);
        border: 1px solid rgba(148, 163, 184, 0.08);
    }

    /* ===== RESPONSIVE ===== */

    @media (max-width: 1050px) {
        .feature-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }

    @media (max-width: 650px) {
        .hero {
            padding: 1.6rem 1.25rem;
            border-radius: 20px;
        }

        .hero-title {
            font-size: 2rem;
        }

        .feature-grid {
            grid-template-columns: 1fr;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# HELPER
# =========================================================

AGENT_LABELS = {
    "research_agent": "Research Agent",
    "market_analyst_agent": "Market Analyst",
    "seo_strategist_agent": "SEO Strategist",
    "content_writer_agent": "Content Writer",
    "reviewer_agent": "Reviewer",
}

def render_html(html: str) -> None:
    clean_html = " ".join(
        line.strip()
        for line in dedent(html).splitlines()
        if line.strip()
    )

    st.markdown(
        clean_html,
        unsafe_allow_html=True,
    )


def format_status(value: str) -> str:
    if not value:
        return "-"

    replacements = {
        "review_completed": "Review selesai",
        "research_completed": "Riset selesai",
        "market_analysis_completed": "Analisis selesai",
        "seo_strategy_completed": "Strategi selesai",
        "content_draft_completed": "Draf selesai",
        "approved_title_only": "Disetujui · Mode Aman",
        "revised": "Direvisi",
        "started": "Dimulai",
    }

    return replacements.get(
        value,
        value.replace("_", " ").title(),
    )


def show_markdown_result(
    icon: str,
    title: str,
    content: str,
) -> None:
    st.markdown(
        f"""
        <div class="result-header">
            <div class="result-title">
                {icon} {escape(title)}
            </div>
            <div class="result-badge">
                HASIL AGENT
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if content:
        st.markdown(content)
    else:
        st.warning("Hasil belum tersedia.")


def run_workflow(
    query: str,
    target_audience: str,
    content_goal: str,
) -> ResearchState:
    initial_state: ResearchState = {
        "query": query,
        "target_audience": target_audience,
        "content_goal": content_goal,
        "retrieved_context": [],
        "research_summary": "",
        "market_analysis": "",
        "seo_strategy": "",
        "content_draft": "",
        "review_result": "",
        "final_content": "",
        "current_agent": "",
        "status": "started",
    }

    result: ResearchState = dict(initial_state)

    progress_container = st.container()

    with progress_container:
        status_text = st.empty()
        progress_bar = st.progress(0)
        step_text = st.empty()

    total_agents = len(AGENT_LABELS)
    completed_agents = 0

    for event in research_workflow.stream(
        initial_state,
        config={"recursion_limit": 20},
        stream_mode="updates",
    ):
        for node_name, update in event.items():
            completed_agents += 1

            label = AGENT_LABELS.get(
                node_name,
                node_name,
            )

            percent = int(
                min(
                    completed_agents / total_agents,
                    1.0,
                )
                * 100
            )

            status_text.info(
                f"⚡ {label} selesai diproses."
            )

            step_text.caption(
                f"Tahap {completed_agents} dari "
                f"{total_agents} · {percent}%"
            )

            progress_bar.progress(
                min(
                    completed_agents / total_agents,
                    1.0,
                )
            )

            if isinstance(update, dict):
                result.update(update)

    progress_bar.progress(1.0)

    status_text.success(
        "✅ Seluruh workflow multi-agent berhasil diselesaikan."
    )

    step_text.caption(
        "5 agent selesai · Hasil siap ditampilkan"
    )

    return result


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-title">
                🚀 NusaMart AI
            </div>
            <div class="sidebar-brand-subtitle">
                Asisten riset pasar dan penyusunan konten SEO
                berbasis orkestrasi multi-agent LLM.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-section-title">Alur Multi-Agent</div>',
        unsafe_allow_html=True,
    )

    workflow_items = [
        ("01", "Research Agent"),
        ("02", "Market Analyst"),
        ("03", "SEO Strategist"),
        ("04", "Content Writer"),
        ("05", "Reviewer Agent"),
    ]

    for number, name in workflow_items:
        st.markdown(
            f"""
            <div class="workflow-item">
                <div class="workflow-number">{number}</div>
                <div class="workflow-name">{name}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="sidebar-section-title">Teknologi</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        `LangGraph` `Groq API` `Qdrant`  
        `Sentence Transformers` `Streamlit`
        """
    )

    st.markdown(
        """
        <div class="safe-mode-card">
            <strong>🛡️ Evidence-Aware Mode</strong><br><br>
            Ketika sumber hanya berupa judul berita, sistem memakai
            jalur aman untuk mencegah penambahan fakta yang belum
            dapat diverifikasi.
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# HERO
# =========================================================

render_html(
    """
    <div class="hero">
        <div class="hero-badge">
            ✦ MULTI-AGENT MARKET INTELLIGENCE
        </div>
        <div class="hero-title">
            Ubah tren pasar menjadi&nbsp;
            <span class="hero-gradient-text">
                strategi konten SEO
            </span>
        </div>
        <div class="hero-description">
            NusaMart AI mengorkestrasi lima agent untuk mencari sumber,
            menganalisis pasar, menyusun strategi SEO, membuat artikel,
            dan melakukan review secara terstruktur.
        </div>
        <div class="hero-tags">
            <span class="hero-tag">⚡ Real-Time Trends</span>
            <span class="hero-tag">🧠 Cloud LLM</span>
            <span class="hero-tag">🔎 Semantic Search</span>
            <span class="hero-tag">🛡️ Evidence-Aware</span>
            <span class="hero-tag">📝 SEO Content</span>
        </div>
    </div>
    """
)


# =========================================================
# FEATURE CARDS
# =========================================================

render_html(
    """
    <div class="feature-grid">
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Riset Tren</div>
            <div class="feature-desc">
                Mengambil sumber relevan dari vector database
                berdasarkan topik pengguna.
            </div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Analisis Pasar</div>
            <div class="feature-desc">
                Mengidentifikasi indikasi peluang, risiko,
                target pembaca, dan batas data.
            </div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Strategi SEO</div>
            <div class="feature-desc">
                Menyusun search intent, keyword, meta description,
                heading, dan CTA.
            </div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">✨</div>
            <div class="feature-title">Konten Terverifikasi</div>
            <div class="feature-desc">
                Membuat dan mereview artikel berdasarkan bukti
                yang tersedia.
            </div>
        </div>
    </div>
    """
)


# =========================================================
# FORM INPUT
# =========================================================

with st.form("market_seo_form"):
    st.markdown(
        """
        <div class="form-header">
            <div class="form-title">
                ⚙️ Konfigurasi Analisis
            </div>
            <div class="form-subtitle">
                Masukkan topik, target pembaca, dan tujuan artikel.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    input_col1, input_col2 = st.columns(2)

    with input_col1:
        query = st.text_input(
            "Topik riset",
            value="",
            placeholder="Masukkan topik riset",
        )

    with input_col2:
        target_audience = st.text_input(
            "Target audiens",
            value="",
            placeholder="Masukkan target audiens",
        )

    content_goal = st.text_area(
        "Tujuan konten",
        value="",
        placeholder="Masukkan tujuan konten",
        height=110,
    )

    submitted = st.form_submit_button(
        "🚀 Jalankan Workflow Multi-Agent",
        type="primary",
        use_container_width=True,
    )


# =========================================================
# PROSES WORKFLOW
# =========================================================

if submitted:
    if not query.strip():
        st.error("Topik riset wajib diisi.")

    elif not target_audience.strip():
        st.error("Target audiens wajib diisi.")

    elif not content_goal.strip():
        st.error("Tujuan konten wajib diisi.")

    else:
        try:
            with st.spinner(
                "Mengambil berita terbaru sesuai topik..."
            ):
                ingestion_result = refresh_realtime_data(
                    query=query.strip(),
                    max_records=10,
                )

            if ingestion_result["stored"] == 0:
                st.warning(
                    "Berita terbaru untuk topik tersebut "
                    "tidak ditemukan. Workflow tidak dijalankan."
                )

                st.session_state.pop(
                    "workflow_result",
                    None,
                )

            else:
                st.success(
                    f"{ingestion_result['stored']} berita terbaru "
                    "berhasil dimasukkan ke basis data."
                )

                with st.spinner(
                    "Mengaktifkan orkestrasi agent..."
                ):
                    workflow_result = run_workflow(
                        query=query.strip(),
                        target_audience=target_audience.strip(),
                        content_goal=content_goal.strip(),
                    )

                st.session_state["workflow_result"] = (
                    workflow_result
                )

        except Exception as error:
            st.error(
                "Workflow gagal dijalankan."
            )
            st.exception(error)


# =========================================================
# HASIL WORKFLOW
# =========================================================

result: dict[str, Any] | None = st.session_state.get(
    "workflow_result"
)

if result:
    st.markdown("---")

    st.markdown(
        "## 📊 Dashboard Hasil"
    )

    st.caption(
        "Ringkasan status orkestrasi multi-agent."
    )

    metric_col1, metric_col2, metric_col3, metric_col4 = (
        st.columns(4)
    )

    current_agent = result.get(
        "current_agent",
        "-",
    )

    with metric_col1:
        st.metric(
            "Agent Terakhir",
            AGENT_LABELS.get(
                current_agent,
                format_status(current_agent),
            ),
        )

    with metric_col2:
        st.metric(
            "Status",
            format_status(
                result.get("status", "-")
            ),
        )

    with metric_col3:
        st.metric(
            "Review",
            format_status(
                result.get("review_result", "-")
            ),
        )

    with metric_col4:
        source_count = len(
            result.get(
                "retrieved_context",
                [],
            )
        )

        st.metric(
            "Sumber",
            f"{source_count} dokumen",
        )

    st.write("")

    tabs = st.tabs(
        [
            "🔍 Ringkasan Riset",
            "📈 Analisis Pasar",
            "🎯 Strategi SEO",
            "📝 Draf Konten",
            "✨ Konten Final",
            "🌐 Sumber",
        ]
    )

    with tabs[0]:
        show_markdown_result(
            "🔍",
            "Ringkasan Riset",
            result.get(
                "research_summary",
                "",
            ),
        )

    with tabs[1]:
        show_markdown_result(
            "📈",
            "Analisis Pasar",
            result.get(
                "market_analysis",
                "",
            ),
        )

    with tabs[2]:
        show_markdown_result(
            "🎯",
            "Strategi SEO",
            result.get(
                "seo_strategy",
                "",
            ),
        )

    with tabs[3]:
        show_markdown_result(
            "📝",
            "Draf Konten",
            result.get(
                "content_draft",
                "",
            ),
        )

    with tabs[4]:
        final_content = result.get(
            "final_content",
            "",
        )

        show_markdown_result(
            "✨",
            "Konten Final",
            final_content,
        )

        if final_content:
            st.markdown("---")
            st.markdown("#### 📥 Unduh Hasil")

            download_col1, download_col2 = (
                st.columns(2)
            )

            with download_col1:
                st.download_button(
                    label="⬇️ Unduh Markdown",
                    data=final_content,
                    file_name="konten_final.md",
                    mime="text/markdown",
                    use_container_width=True,
                )

            with download_col2:
                st.download_button(
                    label="⬇️ Unduh Teks",
                    data=final_content,
                    file_name="konten_final.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

    with tabs[5]:
        retrieved_context = result.get(
            "retrieved_context",
            [],
        )

        st.markdown(
            """
            <div class="result-header">
                <div class="result-title">
                    🌐 Sumber Riset
                </div>
                <div class="result-badge">
                    SEMANTIC SEARCH
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not retrieved_context:
            st.warning(
                "Sumber tidak tersedia."
            )

        else:
            st.caption(
                f"{len(retrieved_context)} sumber "
                "paling relevan ditemukan."
            )

            for index, source in enumerate(
                retrieved_context,
                start=1,
            ):
                payload = source.get(
                    "payload",
                    {},
                )

                title = str(
                    payload.get(
                        "title",
                        "Tanpa judul",
                    )
                )

                with st.expander(
                    f"📄 {index}. {title}"
                ):
                    source_col1, source_col2 = (
                        st.columns(2)
                    )

                    with source_col1:
                        st.markdown(
                            f"""
                            **Jenis sumber**  
                            {payload.get("source_type", "-")}

                            **Waktu publikasi**  
                            {payload.get("published_at", "-")}

                            **Status kesegaran**  
                            {payload.get("freshness_status", "-")}
                            """
                        )

                    with source_col2:
                        score = source.get(
                            "score",
                            0,
                        )

                        st.markdown(
                            f"""
                            **Tingkat bukti**  
                            {payload.get("evidence_level", "-")}

                            **Skor relevansi**  
                            {score:.4f}
                            """
                        )

                    url = payload.get(
                        "url",
                        "",
                    )

                    if url:
                        st.link_button(
                            "🔗 Buka Sumber Berita",
                            url,
                            use_container_width=True,
                        )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="custom-footer">
        NusaMart Market SEO Assistant ·
        Multi-Agent LLM Orchestration ·
        LangGraph × Groq API × Qdrant × Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)