
from backend.services.matcher import find_matching_skills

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

print("\n--- FAISS MATCHING RESULTS ---")

for result in results:
    print(result)
