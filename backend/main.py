
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import tempfile
import os

from backend.services.resume_parser import extract_resume_text
from backend.services.skill_extractor import extract_skills
from backend.services.matcher import (
    calculate_similarity,
    find_matching_skills
)
from backend.services.ai_recommendation import generate_recommendations


# ==========================================
# INITIALIZE FASTAPI
# ==========================================

app = FastAPI(
    title="LLM Resume Matcher",
    description="AI-powered Resume and Job Description Matcher",
    version="2.0"
)

# Similarity threshold
MATCH_THRESHOLD = 0.55


# ==========================================
# HELPER: REMOVE DUPLICATE SKILLS
# ==========================================

def clean_skills(skills):

    unique_skills = []
    seen = set()

    for skill in skills:

        if not isinstance(skill, str):
            continue

        skill = skill.strip()

        if not skill:
            continue

        normalized = skill.lower()

        if normalized not in seen:

            seen.add(normalized)
            unique_skills.append(skill)

    return unique_skills


# ==========================================
# HOME ROUTE
# ==========================================

@app.get("/")
def home():

    return {
        "message": "LLM Resume Matcher API is running!",
        "version": "2.0"
    }


# ==========================================
# RESUME ANALYSIS API
# ==========================================

@app.post("/analyze")
async def analyze_resume(

    resume: UploadFile = File(...),

    job_description: str = Form(...)

):

    # --------------------------------------
    # STEP 1: VALIDATE INPUT
    # --------------------------------------

    if not resume.filename or not resume.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF resume."
        )

    if not job_description.strip():

        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    temp_path = None

    try:

        # ----------------------------------
        # STEP 2: SAVE PDF TEMPORARILY
        # ----------------------------------

        file_content = await resume.read()

        if not file_content:

            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(file_content)
            temp_path = temp_file.name

        # ----------------------------------
        # STEP 3: EXTRACT RESUME TEXT
        # ----------------------------------

        resume_text = extract_resume_text(temp_path)

        if not resume_text or not resume_text.strip():

            raise HTTPException(
                status_code=400,
                detail="Could not extract text from PDF."
            )

        # ----------------------------------
        # STEP 4: EXTRACT SKILLS
        # ----------------------------------

        resume_skills = clean_skills(
            extract_skills(resume_text)
        )

        job_skills = clean_skills(
            extract_skills(job_description)
        )

        # ----------------------------------
        # STEP 5: SEMANTIC SIMILARITY
        # ----------------------------------

        similarity_score = calculate_similarity(
            resume_text,
            job_description
        )

        # ----------------------------------
        # STEP 6: FAISS SKILL MATCHING
        # ----------------------------------

        matching_results = find_matching_skills(
            resume_skills,
            job_skills,
            threshold=MATCH_THRESHOLD
        )

        # Handle cases where resume contains
        # no identifiable skills.

        if job_skills and not resume_skills:

            matching_results = [

                {
                    "job_skill": skill,
                    "resume_skill": None,
                    "similarity": 0.0,
                    "matched": False
                }

                for skill in job_skills

            ]

        # ----------------------------------
        # STEP 7: SKILL GAP ANALYSIS
        # ----------------------------------

        matched_skills = [
            item["job_skill"]
            for item in matching_results
            if item["matched"]
        ]

        missing_skills = [
            item["job_skill"]
            for item in matching_results
            if not item["matched"]
        ]

        total_job_skills = len(job_skills)

        if total_job_skills > 0:

            skill_match_score = (
                len(matched_skills) / total_job_skills
            ) * 100

        else:

            skill_match_score = 0.0

        skill_match_score = round(
            skill_match_score, 2
        )

        # ----------------------------------
        # STEP 8: AI RECOMMENDATIONS
        # ----------------------------------

        recommendations = generate_recommendations(
            resume_text,
            job_description,
            matched_skills,
            missing_skills
        )

        # ----------------------------------
        # STEP 9: RETURN COMPLETE RESULTS
        # ----------------------------------

        return {

            "message": "Resume analysis completed successfully",

            "semantic_similarity_score": similarity_score,

            "skill_match_score": skill_match_score,

            "resume_skills": resume_skills,

            "job_skills": job_skills,

            "matched_skills": matched_skills,

            "missing_skills": missing_skills,

            "skill_matching_details": matching_results,

            "ai_recommendations": recommendations

        }

    # --------------------------------------
    # ERROR HANDLING
    # --------------------------------------

    except HTTPException:

        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )

    # --------------------------------------
    # CLEANUP TEMPORARY PDF
    # --------------------------------------

    finally:

        if temp_path and os.path.exists(temp_path):

            os.remove(temp_path)
