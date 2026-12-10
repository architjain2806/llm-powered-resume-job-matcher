
from backend.services.resume_parser import extract_resume_text

from backend.services.skill_extractor import extract_skills

from backend.services.ai_recommendation import generate_recommendations


# Read resume
resume_text = extract_resume_text("sample_resume.pdf")


# Extract resume skills
resume_skills = extract_skills(resume_text)


# Sample job description
job_description = """
We are looking for a Python developer
with knowledge of Python, SQL, React,
FastAPI, Docker and Machine Learning.
"""


# Extract job skills
job_skills = extract_skills(job_description)


# Identify matched skills
matched_skills = [
    skill for skill in job_skills
    if skill in resume_skills
]


# Identify missing skills
missing_skills = [
    skill for skill in job_skills
    if skill not in resume_skills
]


# Generate AI recommendations
recommendations = generate_recommendations(
    resume_text,
    job_description,
    matched_skills,
    missing_skills
)


print("\n--- AI RESUME RECOMMENDATIONS ---\n")

print(recommendations)
