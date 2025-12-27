import os
import openai

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY


def generate_resume(profile: dict) -> str:
    """Generate a resume text from a user profile dict using OpenAI."""
    name = profile.get("name", "")
    email = profile.get("email", "")
    summary = profile.get("summary", "")
    experience = profile.get("experience", "")
    education = profile.get("education", "")
    skills = profile.get("skills", "")

    prompt = (
        "You are an expert resume writer. Given the user information, write a concise, ATS-friendly resume in plain text."
        " Include bullets for experience and a skills section."
        "\n\nUser profile:\n"
        f"Name: {name}\nEmail: {email}\nSummary: {summary}\nExperience:\n{experience}\nEducation:\n{education}\nSkills: {skills}\n\n"
        "Respond with the finished resume text only."
    )

    if not OPENAI_API_KEY:
        # Fallback: simple template
        parts = [f"{name}", email, "\nSummary:\n" + summary, "\nExperience:\n" + experience, "\nEducation:\n" + education, "\nSkills:\n" + skills]
        return "\n\n".join(p for p in parts if p)

    try:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=800,
            temperature=0.2,
        )
        text = resp["choices"][0]["message"]["content"].strip()
        return text
    except Exception as e:
        # Return a basic template on error
        return f"Error generating via OpenAI: {e}\n\nFallback resume:\nName: {name}\nSummary: {summary}\nExperience:\n{experience}\nEducation:\n{education}\nSkills:\n{skills}"
