
import streamlit as st
import requests
import json
from datetime import datetime


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Matcher",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/analyze"


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background: #172033;
    border: 1px solid #273449;
    padding: 22px;
    border-radius: 14px;
    text-align: center;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
}

.metric-value {
    color: #60a5fa;
    font-size: 34px;
    font-weight: 800;
    margin-top: 8px;
}

.skill-card {
    background: #172033;
    border: 1px solid #273449;
    border-radius: 12px;
    padding: 14px;
    margin-bottom: 10px;
    color: #e5e7eb;
}

.section-title {
    color: #ffffff;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: #172033;
    border: 1px solid #273449;
    border-radius: 14px;
    padding: 20px;
}

.stButton > button {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 9px;
    height: 48px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 📄 Resume Matcher")

    st.caption("AI-powered career assistant")

    st.divider()

    st.markdown("### Dashboard")

    st.markdown("🔍 Resume Analysis")
    st.markdown("🧠 Skill Gap Detection")
    st.markdown("✨ AI Recommendations")

    st.divider()

    st.markdown("### Technology Stack")

    st.caption("Python")
    st.caption("Sentence Transformers")
    st.caption("FAISS")
    st.caption("FastAPI")
    st.caption("Ollama / Llama 3.2")

    st.divider()

    st.caption("Version 1.0.0")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">AI Resume & Job Matcher</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze your resume, discover skill gaps and get '
    'AI-powered career recommendations.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# INPUT SECTION
# ==========================================

st.markdown(
    '<div class="section-title">01. Upload Your Resume</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"],
    help="Only PDF files are supported."
)

st.markdown(
    '<div class="section-title">02. Job Description</div>',
    unsafe_allow_html=True
)

job_description = st.text_area(
    "Paste the complete job description",
    height=220,
    placeholder=(
        "Paste the job description here...\n\n"
        "Example:\n"
        "We are looking for a Python developer "
        "with experience in SQL, FastAPI and React."
    )
)


# ==========================================
# ANALYSIS FUNCTION
# ==========================================

if st.button("🚀 Analyze My Resume", use_container_width=True):

    if uploaded_file is None:

        st.error("Please upload your resume PDF.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        with st.spinner(
            "Analyzing resume using Sentence Transformers, "
            "FAISS and Ollama AI..."
        ):

            try:

                files = {
                    "resume": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                data = {
                    "job_description": job_description
                }

                response = requests.post(
                    API_URL,
                    files=files,
                    data=data,
                    timeout=300
                )

                response.raise_for_status()

                result = response.json()

                st.session_state["analysis_result"] = result

                st.session_state["analysis_filename"] = uploaded_file.name

                st.session_state["analysis_time"] = datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to FastAPI. "
                    "Please start the backend server."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Analysis timed out. Please try again."
                )

            except requests.exceptions.HTTPError as error:

                st.error(
                    f"Backend error: {error.response.text}"
                )

            except Exception as error:

                st.error(f"Unexpected error: {error}")


# ==========================================
# DISPLAY RESULTS
# ==========================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    st.divider()

    st.markdown(
        '<div class="section-title">03. Analysis Overview</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Resume: {st.session_state['analysis_filename']} "
        f"| Analyzed: {st.session_state['analysis_time']}"
    )

    # --------------------------------------
    # SCORE CARDS
    # --------------------------------------

    col1, col2 = st.columns(2)

    semantic_score = result["semantic_similarity_score"]
    skill_score = result["skill_match_score"]

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Semantic Similarity
            </div>
            <div class="metric-value">
                {semantic_score:.2f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(
            max(0.0, min(1.0, semantic_score / 100))
        )

    with col2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                Skill Match Score
            </div>
            <div class="metric-value">
                {skill_score:.2f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(
            max(0.0, min(1.0, skill_score / 100))
        )

    st.caption(
        "These are similarity-based indicators, not a guarantee "
        "of interview selection or job suitability."
    )

    # --------------------------------------
    # SKILLS OVERVIEW
    # --------------------------------------

    st.markdown(
        '<div class="section-title">04. Extracted Skills</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Resume Skills")

        for skill in result["resume_skills"]:

            st.markdown(
                f'<div class="skill-card">🔹 {skill}</div>',
                unsafe_allow_html=True
            )

    with col2:

        st.markdown("### Job Requirements")

        for skill in result["job_skills"]:

            st.markdown(
                f'<div class="skill-card">📌 {skill}</div>',
                unsafe_allow_html=True
            )

    # --------------------------------------
    # SKILL GAP ANALYSIS
    # --------------------------------------

    st.markdown(
        '<div class="section-title">05. Skill Gap Analysis</div>',
        unsafe_allow_html=True
    )

    matched = result["matched_skills"]
    missing = result["missing_skills"]

    col1, col2 = st.columns(2)

    with col1:

        st.success(f"Matched Skills: {len(matched)}")

        if matched:

            for skill in matched:
                st.markdown(f"🟢 **{skill}**")

        else:

            st.write("No matched skills identified.")

    with col2:

        st.error(f"Missing Skills: {len(missing)}")

        if missing:

            for skill in missing:
                st.markdown(f"🔴 **{skill}**")

        else:

            st.write("No missing skills identified.")

    # --------------------------------------
    # AI RECOMMENDATIONS
    # --------------------------------------

    st.markdown(
        '<div class="section-title">'
        '06. AI-Powered Recommendations'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="info-card">',
        unsafe_allow_html=True
    )

    st.markdown(result["ai_recommendations"])

    st.markdown("</div>", unsafe_allow_html=True)

    st.caption(
        "AI suggestions are advisory. Verify all examples and "
        "metrics before adding them to your actual resume."
    )

    # --------------------------------------
    # FAISS DETAILS
    # --------------------------------------

    with st.expander("🔍 View FAISS Matching Details"):

        st.json(result["skill_matching_details"])

    # --------------------------------------
    # DOWNLOAD REPORT
    # --------------------------------------

    st.markdown(
        '<div class="section-title">07. Download Analysis</div>',
        unsafe_allow_html=True
    )

    report = {
        "resume": st.session_state["analysis_filename"],
        "analysis_date": st.session_state["analysis_time"],
        "semantic_similarity_score": semantic_score,
        "skill_match_score": skill_score,
        "resume_skills": result["resume_skills"],
        "job_skills": result["job_skills"],
        "matched_skills": matched,
        "missing_skills": missing,
        "ai_recommendations": result["ai_recommendations"],
        "faiss_matching_details": result["skill_matching_details"]
    }

    report_json = json.dumps(
        report,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="📥 Download Analysis Report (JSON)",
        data=report_json,
        file_name="resume_analysis_report.json",
        mime="application/json",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center style='color:#94a3b8;'>"
    "AI Resume Matcher | Built with Python, "
    "FAISS, FastAPI and Ollama"
    "</center>",
    unsafe_allow_html=True
)
