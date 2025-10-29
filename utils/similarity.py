from typing import List, Tuple
from .preprocessing import extract_keywords

def ats_score(job_desc: str, resume_text: str) -> Tuple[float, List[str]]:
    """
    Returns ATS score out of 100 and missing keywords
    """
    jd_keywords = extract_keywords(job_desc)
    resume_keywords = extract_keywords(resume_text)

    if not jd_keywords:
        return 0.0, list(jd_keywords)

    matched = jd_keywords & resume_keywords
    score_kw = len(matched) / len(jd_keywords) * 100
    missing = list(jd_keywords - resume_keywords)
    return round(score_kw, 2), missing
