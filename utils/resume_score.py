def calculate_resume_score(
    name,
    email,
    phone,
    linkedin,
    github,
    education,
    experience,
    skills
):

    score = 0
    feedback = []

    # Name
    if name != "Not Found":
        score += 10
    else:
        feedback.append("Add your full name.")

    # Email
    if email != "Not Found":
        score += 10
    else:
        feedback.append("Add a professional email address.")

    # Phone
    if phone != "Not Found":
        score += 10
    else:
        feedback.append("Add your phone number.")

    # LinkedIn
    if linkedin != "Not Found":
        score += 10
    else:
        feedback.append("Add your LinkedIn profile.")

    # GitHub
    if github != "Not Found":
        score += 10
    else:
        feedback.append("Add your GitHub profile.")

    # Education
    if education != "Not Found":
        if len(education.split()) > 50:
             score += 15
        else:
            score += 10
    else:
        feedback.append("Education section missing.")

    # Experience
    length = len(experience.split())

    if length > 200:
        score += 15

    elif length > 120:
        score += 12

    elif length > 50:
        score += 8

    elif length > 0:
        score += 4
    else:
        feedback.append("Experience section missing.")

    # Skills
    num_skills = len(skills)

    if num_skills >= 20:
        score += 20

    elif num_skills >= 15:
        score += 18

    elif num_skills >= 10:
        score += 15

    elif num_skills >= 5:
        score += 10

    elif num_skills >= 1:
        score += 5
    else:
        feedback.append("Add more technical skills.")

    return score, feedback