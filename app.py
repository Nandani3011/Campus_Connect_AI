import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
gemini_model = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env file")

if not gemini_model:
    raise ValueError("GEMINI_MODEL is missing from .env file")

client = genai.Client(api_key=api_key)


def generate_opportunities(student_profile):

    prompt = f"""
    You are CampusConnect AI, an AI-powered student opportunity discovery assistant.

    Analyse the following student profile and recommend relevant opportunities.

    STUDENT PROFILE:
    {json.dumps(student_profile, indent=2)}

    Recommend opportunities from these categories:
    - Internships
    - Jobs
    - Hackathons
    - Competitions
    - Scholarships
    - Startup opportunities

    Match opportunities according to the student's:
    - Course and academic year
    - Skills
    - Interests
    - Preferred location
    - Experience level

    Provide beginner-friendly and realistic recommendations.

    Do not invent application deadlines or claim that an opportunity
    is currently open without verification.

    Return ONLY valid JSON in the following structure:

    {{
        "student_summary": "Brief analysis of the student profile",
        "recommendations": [
            {{
                "opportunity_name": "Name of opportunity or opportunity type",
                "category": "Internship/Job/Hackathon/etc.",
                "description": "Brief description",
                "match_reason": "Why this opportunity matches the student",
                "eligibility": "Suggested eligibility requirements to check",
                "preparation_tips": [
                    "First preparation tip",
                    "Second preparation tip"
                ],
                "where_to_find": "Relevant official platform or organisation"
            }}
        ],
        "career_advice": [
            "First career suggestion",
            "Second career suggestion"
        ]
    }}

    Provide 5 relevant recommendations.
    """

    response = client.models.generate_content(
        model=gemini_model,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    return result