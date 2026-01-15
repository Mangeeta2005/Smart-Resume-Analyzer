import pandas as pd

def match_skills(resume_text, job_desc):
    skills = pd.read_csv("data/skills.csv")["skills"].tolist()

    resume_skills = {s for s in skills if s in resume_text}
    job_skills = {s for s in skills if s in job_desc.lower()}

    matched = resume_skills & job_skills
    missing = job_skills - resume_skills

    score = round((len(matched) / len(job_skills)) * 100, 2) if job_skills else 0

    return {
        "match_score": score,
        "matched_skills": list(matched),
        "missing_skills": list(missing)
    }
