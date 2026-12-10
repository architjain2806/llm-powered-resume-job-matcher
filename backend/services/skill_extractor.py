
import re

SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "SQL",
    "React",
    "JavaScript",
    "TypeScript",
    "HTML",
    "CSS",
    "Machine Learning",
    "Deep Learning",
    "FastAPI",
    "Flask",
    "Django",
    "Docker",
    "AWS",
    "Git",
    "Data Structures",
    "MongoDB",
    "MySQL",
    "TensorFlow",
    "PyTorch",
    "Node.js",
    "REST API",
    "Spring Boot"
]


def extract_skills(text):

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def analyze_skill_gap(matching_results):

    matched_skills = []
    missing_skills = []

    for result in matching_results:

        if result["matched"]:
            matched_skills.append(result["job_skill"])

        else:
            missing_skills.append(result["job_skill"])

    total_skills = len(matching_results)

    match_score = (
        len(matched_skills) / total_skills * 100
        if total_skills > 0 else 0
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_score": round(match_score, 2)
    }
