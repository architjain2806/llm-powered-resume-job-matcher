
import requests


# ---------------------------------------
# OLLAMA CONFIGURATION
# ---------------------------------------

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "llama3.2:3b"

TIMEOUT = 180


# ---------------------------------------
# FUNCTION: GENERATE AI RECOMMENDATIONS
# ---------------------------------------

def generate_recommendations(
    resume_text,
    job_description,
    matched_skills,
    missing_skills
):

    # Validate input
    if not resume_text.strip():
        return "Error: Resume text is empty."

    if not job_description.strip():
        return "Error: Job description is empty."

    # Prepare AI prompt
    prompt = f"""
You are an expert resume reviewer and career advisor.

Analyze the candidate's resume against the given job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

MATCHED SKILLS:
{matched_skills}

MISSING SKILLS:
{missing_skills}

Provide your analysis using these sections:

1. Resume Improvement Suggestions
2. Important Missing Skills
3. Relevant Project Recommendations
4. Important ATS Keywords
5. Three Actionable Improvements


IMPORTANT RULES:
- Never invent candidate experience.
- Never claim the candidate knows missing skills.
- Never invent percentages, metrics, achievements, or statistics.
- Never assume experience that is not explicitly present in the resume.
- If measurable results are unavailable, suggest adding metrics without creating example numbers.
- Clearly distinguish existing skills from missing skills.
- Give practical and specific suggestions.
- Recommend truthful resume improvements.
- Focus on the job requirements.
- Use clear and professional language.
- Avoid unnecessary repetition.
"""

    # Ollama request payload
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 1000
        }
    }

    try:

        # Send request to local Ollama server
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

        # Extract generated response
        ai_response = result.get("response", "").strip()

        if not ai_response:
            return "Error: Ollama returned an empty response."

        return ai_response

    except requests.exceptions.ConnectionError:

        return (
            "Error: Ollama server is not running. "
            "Please start Ollama and try again."
        )

    except requests.exceptions.Timeout:

        return (
            "Error: AI response timed out. "
            "Please try again."
        )

    except requests.exceptions.HTTPError as error:

        return f"Error: Ollama HTTP request failed: {error}"

    except (ValueError, KeyError):

        return "Error: Invalid response received from Ollama."

    except requests.exceptions.RequestException as error:

        return f"Error connecting to Ollama: {error}"
