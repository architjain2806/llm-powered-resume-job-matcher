
from backend.services.matcher import find_matching_skills
from backend.services.skill_extractor import analyze_skill_gap

resume_skills = [
    "Python",
    "SQL",
    "React",
    "Java"
]

job_skills = [
    "Python programming",
    "Database management",
    "Frontend development",
    "Machine Learning"
]

results = find_matching_skills(
    resume_skills,
    job_skills
)

analysis = analyze_skill_gap(results)

print("\n--- SKILL GAP ANALYSIS ---")

print("Matched Skills:", analysis["matched_skills"])

print("Missing Skills:", analysis["missing_skills"])

print("Skill Match Score:", analysis["skill_match_score"], "%")
