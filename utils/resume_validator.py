def is_resume(text):
    """
    Checks whether the uploaded document
    appears to be a resume.
    """

    keywords = [
        "education",
        "experience",
        "skills",
        "projects",
        "certifications",
        "internship",
        "objective",
        "summary",
        "linkedin",
        "email",
        "phone"
    ]

    text = text.lower()

    score = 0

    for keyword in keywords:

        if keyword in text:

            score += 1

    return score >= 3