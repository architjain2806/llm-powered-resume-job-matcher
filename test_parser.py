
from backend.services.resume_parser import extract_resume_text

file_path = "sample_resume.pdf"

text = extract_resume_text(file_path)

print("\n--- EXTRACTED RESUME TEXT ---\n")
print(text)
