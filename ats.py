import re
from collections import Counter

STOPWORDS = {
    "and",
    "or",
    "the",
    "a",
    "an",
    "with",
    "to",
    "for",
    "of",
    "in",
}


def tokenize(text: str):
    tokens = re.findall(r"[A-Za-z0-9\+\#\-]+", text.lower())
    return [t for t in tokens if t and t not in STOPWORDS]


def score_resume(resume_text: str, job_description: str) -> dict:
    """Return a simple ATS score and breakdown based on keyword overlap and basic heuristics."""
    if not job_description:
        return {"score": 0, "details": "No job description provided"}

    jd_tokens = set(tokenize(job_description))
    res_tokens = Counter(tokenize(resume_text))

    if not jd_tokens:
        return {"score": 0, "details": "No keywords extracted from JD"}

    matched = sum(1 for t in jd_tokens if t in res_tokens)
    pct = matched / max(1, len(jd_tokens))

    # Length heuristic
    length = len(resume_text.split())
    length_score = 1.0 if 300 <= length <= 900 else (0.8 if length < 300 else 0.9)

    final_score = int(pct * 80 * length_score)  # up to 80 from keyword match

    # Formatting heuristics
    bullets = resume_text.count("- ") + resume_text.count("•")
    if bullets >= 3:
        final_score += 10

    # Skills block heuristic
    if "skills" in resume_text.lower():
        final_score += 5

    final_score = min(100, final_score)

    details = {
        "keywords_total": len(jd_tokens),
        "keywords_matched": matched,
        "length_words": length,
        "bullets": bullets,
    }

    return {"score": final_score, "details": details}
