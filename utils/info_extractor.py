import re

# -----------------------------------------
# Extract Email
# -----------------------------------------
def extract_email(text):

    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# -----------------------------------------
# Extract Phone Number
# -----------------------------------------
def extract_phone(text):

    pattern = r'(\+91[- ]?)?[6-9]\d{9}'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# -----------------------------------------
# Extract LinkedIn
# -----------------------------------------
def extract_linkedin(text):

    pattern = r'(https?://)?(www\.)?linkedin\.com/[^\s]+'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# -----------------------------------------
# Extract GitHub
# -----------------------------------------
def extract_github(text):

    pattern = r'(https?://)?(www\.)?github\.com/[^\s]+'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# -----------------------------------------
# Extract Candidate Name
# -----------------------------------------

def extract_name(text):
    """
    Extract candidate name from the first few lines
    of the resume.
    """

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Skip lines containing these keywords
        skip_words = [
            "resume",
            "email",
            "phone",
            "linkedin",
            "github",
            "objective",
            "summary",
            "skills",
            "education",
            "experience"
        ]

        if any(word in line.lower() for word in skip_words):
            continue

        # Name should have 2–4 words
        words = line.split()

        if 2 <= len(words) <= 4:

            # Ensure every word starts with a letter
            if all(word[0].isalpha() for word in words):
                return line

    return "Not Found"