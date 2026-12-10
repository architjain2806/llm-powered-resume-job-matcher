
from backend.services.resume_parser import extract_resume_text
from backend.services.skill_extractor import extract_skills

file_path = "sample_resume.pdf"

resume_text = extract_resume_text(file_path)

skills = extract_skills(resume_text)

print("\n--- EXTRACTED SKILLS ---\n")

for skill in skills:
    print(skill)

print("\nTotal Skills Found:", len(skills))
