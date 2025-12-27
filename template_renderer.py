from jinja2 import Environment, FileSystemLoader, select_autoescape
import os

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")
env = Environment(loader=FileSystemLoader(TEMPLATE_DIR), autoescape=select_autoescape(["html"]))


def render_resume(profile: dict, resume_text: str, template_name: str = "default") -> dict:
    """Render resume into plain text and HTML using the selected template.

    Returns a dict with keys: `plain` and `html`.
    """
    # Prepare context
    ctx = dict(
        name=profile.get("name", ""),
        email=profile.get("email", ""),
        summary=profile.get("summary", ""),
        experience=profile.get("experience", resume_text),
        education=profile.get("education", ""),
        skills=profile.get("skills", ""),
        resume_text=resume_text,
    )

    # Choose template file
    template_map = {
        "modern": "resume_modern.html",
        "classic": "resume_classic.html",
        "creative": "resume_creative.html",
    }
    tpl_file = template_map.get(template_name, None)
    if tpl_file and os.path.exists(os.path.join(TEMPLATE_DIR, tpl_file)):
        tpl = env.get_template(tpl_file)
        html = tpl.render(**ctx)
    else:
        # fallback: simple HTML assembly
        html = f"<h1>{ctx['name']}</h1><div>{ctx['email']}</div><h3>Summary</h3><div>{ctx['summary']}</div><h3>Experience</h3><div>{ctx['experience']}</div><h3>Education</h3><div>{ctx['education']}</div><h3>Skills</h3><div>{ctx['skills']}</div>"

    # Plain text version: prefer resume_text but include header lines
    plain_parts = [ctx['name'], ctx['email'], "\nSummary:\n" + ctx['summary'], "\nExperience:\n" + ctx['experience'], "\nEducation:\n" + ctx['education'], "\nSkills:\n" + ctx['skills']]
    plain = "\n\n".join(p for p in plain_parts if p)

    return {"plain": plain, "html": html}
