
from backend.services.matcher import calculate_similarity


resume_text = """
I have experience in Python programming,
SQL databases and developing web applications.
"""

job_description = """
Looking for a developer with knowledge
of Python development, database management
and web application development.
"""

score = calculate_similarity(
    resume_text,
    job_description
)

print("\n--- SEMANTIC MATCHING RESULT ---")

print("Resume Match Score:", score, "%")
