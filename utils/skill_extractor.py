# -----------------------------------------
# Technical Skills Database
# -----------------------------------------

SKILLS_DB = [

    # Programming Languages
    "Python", "Java", "C", "C++", "C#", "JavaScript",
    "TypeScript", "PHP", "R", "Go", "Kotlin", "Swift",

    # Web Development
    "HTML", "CSS", "Bootstrap", "Tailwind", "React",
    "Angular", "Vue", "NodeJS", "Express", "Django",
    "Flask", "FastAPI",

    # Databases
    "SQL", "MySQL", "PostgreSQL", "MongoDB",
    "SQLite", "Oracle", "Firebase",

    # AI / ML
    "Machine Learning", "Deep Learning",
    "TensorFlow", "PyTorch", "Scikit-learn",
    "OpenCV", "YOLO", "NLP", "Computer Vision",

    # Data Science
    "NumPy", "Pandas", "Matplotlib",
    "Seaborn", "Power BI", "Tableau",

    # Cloud
    "AWS", "Azure", "Google Cloud", "Docker",
    "Kubernetes",

    # Tools
    "Git", "GitHub", "Linux", "VS Code",
    "Jupyter", "Colab",

    # Soft Skills
    "Communication", "Leadership",
    "Problem Solving", "Teamwork"
]


# -----------------------------------------
# Skill Extraction Function
# -----------------------------------------

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:

        if skill.lower() in text:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))