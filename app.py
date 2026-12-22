
import re
from pathlib import Path
from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.resume_parser import extract_resume_text
from src.analyzer import analyze_resume, recommend_jobs

st.set_page_config(
    page_title="CareerIQ | AI Resume Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "jobs_dataset.csv"

# ================= UI DESIGN =================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
    color: #172554;
}

[data-testid="stSidebar"] {
    background: #101C36;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 12px;
    border-radius: 10px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #253858;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3, p, label {
    color: #172554;
}

.hero {
    background: linear-gradient(120deg, #14264B, #244B83, #2563EB);
    border-radius: 22px;
    padding: 32px;
    margin-bottom: 22px;
    box-shadow: 0 8px 24px rgba(37,99,235,0.16);
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin: 8px 0;
}

.hero p {
    color: #DBEAFE;
    font-size: 16px;
    margin: 0;
}

.eyebrow {
    color: #BFDBFE;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.kpi {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 18px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 4px 14px rgba(15,23,42,0.05);
}

.kpi-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.kpi-label {
    color: #64748B;
    font-size: 14px;
}

.kpi-value {
    color: #172554;
    font-size: 32px;
    font-weight: 750;
}

.job-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 14px;
    box-shadow: 0 3px 12px rgba(15,23,42,0.05);
}

.job-title {
    font-size: 22px;
    font-weight: 700;
    color: #172554;
}

.job-meta {
    color: #64748B;
    font-size: 14px;
}

.score {
    font-size: 28px;
    font-weight: 700;
    color: #2563EB;
}

.skill {
    display: inline-block;
    background: #DBEAFE;
    color: #1D4ED8;
    padding: 7px 14px;
    border-radius: 20px;
    margin: 4px;
    font-weight: 600;
    font-size: 14px;
}

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #94A3B8;
    border-radius: 16px;
    padding: 18px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 16px;
}

.stButton button, .stDownloadButton button {
    background: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
}

.footer {
    color: #64748B;
    font-size: 12px;
    text-align: center;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ================= LOAD DATA =================

@st.cache_data
def load_jobs():
    return pd.read_csv(DATA_PATH)

jobs = load_jobs()


# ================= COMPONENTS =================

def metric_card(icon, label, value):
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{escape(str(label))}</div>
        <div class="kpi-value">{escape(str(value))}</div>
    </div>
    """, unsafe_allow_html=True)


def skill_badges(skills):
    badges = "".join(
        f'<span class="skill">{escape(str(skill))}</span>'
        for skill in sorted(skills)
    )
    st.markdown(badges, unsafe_allow_html=True)


def score_gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=max(0, min(100, float(score))),
        number={
            "suffix": "%",
            "font": {"size": 38, "color": "#172554"}
        },
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#2563EB"},
            "bgcolor": "#E2E8F0",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 40], "color": "#FEE2E2"},
                {"range": [40, 70], "color": "#FEF3C7"},
                {"range": [70, 100], "color": "#DCFCE7"}
            ]
        }
    ))

    fig.update_layout(
        height=230,
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#172554",
        margin=dict(l=25, r=25, t=15, b=10)
    )

    return fig


# ================= SIDEBAR =================

with st.sidebar:
    st.markdown("# 🎯 CareerIQ")
    st.caption("AI Career Intelligence")
    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "🏠 Dashboard",
            "📄 Resume Analyzer",
            "💼 Job Matches",
            "📊 Skill Analysis",
            "📥 Reports"
        ]
    )

    st.divider()
    st.caption("AI Resume Analyzer")
    st.caption("Version 2.0 | NLP Engine")


# ================= HEADER =================

st.markdown("""
<div class="hero">
    <div class="eyebrow">AI CAREER PLATFORM</div>
    <h1>CareerIQ Dashboard</h1>
    <p>Analyze your resume, discover skills and find
    the right career opportunities.</p>
</div>
""", unsafe_allow_html=True)


# ================= UPLOAD =================

uploaded = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx"],
    help="Upload a text-based PDF or DOCX file."
)

if uploaded is None:
    a, b, c = st.columns(3)

    with a:
        metric_card("💼", "Available Job Roles", len(jobs))
    with b:
        metric_card("📄", "Supported Formats", "PDF / DOCX")
    with c:
        metric_card("🧠", "Matching Engine", "TF-IDF")

    st.info("Upload your resume to start AI analysis.")

    st.subheader("How it works")

    a, b, c = st.columns(3)

    with a:
        metric_card("01", "Upload Resume", "Upload")
    with b:
        metric_card("02", "Extract Skills", "Analyze")
    with c:
        metric_card("03", "Find Job Matches", "Recommend")

    st.stop()


# ================= ANALYZE RESUME =================

try:
    resume_text = extract_resume_text(uploaded)

    if len(resume_text.strip()) < 40:
        st.error("Please upload a text-based PDF or DOCX.")
        st.stop()

    result = analyze_resume(resume_text)

    recommendations = recommend_jobs(
        resume_text,
        result["skills"],
        jobs
    )

    if recommendations.empty:
        st.warning("No job recommendations available.")
        st.stop()

except Exception as exc:
    st.error(f"Analysis failed: {exc}")
    st.stop()

best = recommendations.iloc[0]


# ================= DASHBOARD =================

if page == "🏠 Dashboard":

    st.subheader("Overview")

    a, b, c, d = st.columns(4)

    with a:
        metric_card("🎯", "Skills Detected",
                    len(result["skills"]))

    with b:
        metric_card("⭐", "Best Match",
                    f'{best["match_score"]:.1f}%')

    with c:
        metric_card("💼", "Job Roles", len(jobs))

    with d:
        metric_card("📝", "Resume Words",
                    len(re.findall(r"\b\w+\b", resume_text)))

    st.write("")

    left, right = st.columns([1, 1.5])

    with left:
        with st.container(border=True):
            st.subheader("Best Match")

            st.markdown(
                f'### {escape(str(best["job_title"]))}'
            )

            st.caption(str(best["category"]))

            st.plotly_chart(
                score_gauge(best["match_score"]),
                use_container_width=True
            )

            st.caption("Resume compatibility score")

    with right:
        with st.container(border=True):
            st.subheader("Top Job Matches")

            top = recommendations.head(5).iloc[::-1]

            fig = go.Figure(go.Bar(
                x=top["match_score"],
                y=top["job_title"],
                orientation="h",
                marker_color="#2563EB",
                text=[
                    f"{v:.1f}%"
                    for v in top["match_score"]
                ],
                textposition="auto"
            ))

            fig.update_layout(
                height=340,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#172554",
                xaxis=dict(
                    range=[0, 100],
                    title="Match score (%)"
                ),
                margin=dict(l=10, r=15, t=15, b=35)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with st.container(border=True):
        st.subheader("Detected Skills")

        if result["skills"]:
            skill_badges(result["skills"])
        else:
            st.info("No recognized skills detected.")


# ================= RESUME ANALYZER =================

elif page == "📄 Resume Analyzer":

    st.subheader("Resume Insights")

    a, b, c = st.columns(3)

    with a:
        metric_card("📧", "Email Detected",
                    "Yes" if result["email"] else "No")

    with b:
        metric_card("📱", "Phone Detected",
                    "Yes" if result["phone"] else "No")

    with c:
        metric_card("📁", "Projects",
                    "Yes" if result["has_projects"] else "No")

    st.subheader("Extracted Resume")

    st.text_area(
        "Resume content",
        value=resume_text,
        height=400,
        disabled=True
    )


# ================= JOB MATCHES =================

elif page == "💼 Job Matches":

    st.subheader("Recommended Job Roles")

    for i, (_, job) in enumerate(
        recommendations.head(5).iterrows(), start=1
    ):
        with st.container(border=True):
            st.markdown(
                f'### {i}. {escape(str(job["job_title"]))}'
            )

            st.caption(
                f'{job["category"]} | {job["location"]}'
            )

            score = max(
                0, min(100, float(job["match_score"]))
            )

            st.metric("Compatibility", f"{score:.1f}%")
            st.progress(score / 100)

            st.write("**Matched skills:**",
                     job["matched_skills"])

            st.write("**Skills not detected:**",
                     job["missing_skills"])

    st.caption(
        "Scores are based on text similarity and skill "
        "matching, not hiring decisions."
    )


# ================= SKILL ANALYSIS =================

elif page == "📊 Skill Analysis":

    st.subheader("Technical Skills")

    with st.container(border=True):
        st.metric("Total Skills Detected",
                  len(result["skills"]))

        if result["skills"]:
            skill_badges(result["skills"])
        else:
            st.info("No recognized skills detected.")

    with st.container(border=True):
        st.subheader("Suggested Skills")

        if result["missing_common"]:
            skill_badges(result["missing_common"])
        else:
            st.write("No additional suggestions.")

        st.caption(
            "Only add skills to your resume if you "
            "genuinely possess them."
        )


# ================= REPORTS =================

elif page == "📥 Reports":

    st.subheader("Download Analysis Report")

    report = [
        "CAREERIQ - AI RESUME ANALYSIS",
        "",
        "Detected Skills:",
        ", ".join(sorted(result["skills"])),
        "",
        "TOP 5 JOB RECOMMENDATIONS"
    ]

    for _, job in recommendations.head(5).iterrows():
        report.append(
            f'{job["job_title"]}: '
            f'{job["match_score"]:.1f}%'
        )
        report.append(
            f'Matched: {job["matched_skills"]}'
        )
        report.append(
            f'Not detected: {job["missing_skills"]}'
        )
        report.append("")

    st.download_button(
        "Download Report",
        data="\n".join(report),
        file_name="CareerIQ_Analysis.txt",
        mime="text/plain"
    )

st.markdown("""
<div class="footer">
    CareerIQ | AI Resume Analyzer | NLP Recommendation System
</div>
""", unsafe_allow_html=True)
