import re

# -----------------------------------------
# Text Preprocessing
# -----------------------------------------

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# -----------------------------------------
# ATS Score Calculator
# -----------------------------------------

def calculate_ats_score(job_description, resume_skills):

    # Clean Job Description
    jd = preprocess(job_description)

    # Convert resume skills to lowercase
    resume_skills = list(set([skill.strip().lower() for skill in resume_skills]))

    # Skills expected in the Job Description
    jd_skills = []

    common_skills = [
        "python","java","c","c++","c#","html","css",
        "javascript","react","node","express",
        "sql","mysql","mongodb","git","github",
        "aws","azure","docker","kubernetes",
        "machine learning","deep learning","tensorflow",
        "pytorch","pandas","numpy","opencv",
        "flask","django","streamlit",
        "communication","leadership","problem solving",
        "go","r","excel","power bi","tableau"
    ]

    for skill in common_skills:
        if skill in jd:
            jd_skills.append(skill)

    matched_skills = []
    missing_skills = []

    for skill in jd_skills:

        if skill.lower() in resume_skills:
            matched_skills.append(skill.title())
        else:
            missing_skills.append(skill.title())

    # Calculate ATS Score
    if len(jd_skills) == 0:
        ats_score = 0
    else:
        ats_score = round(
            (len(matched_skills) / len(jd_skills)) * 100,
            2
        )

    return ats_score, matched_skills, missing_skills