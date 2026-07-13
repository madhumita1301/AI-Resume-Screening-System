import re


# -----------------------------------------------------
# Section Heading Variations
# -----------------------------------------------------

SECTION_HEADINGS = {
    "education": [
        "education",
        "academic qualification",
        "academic qualifications",
        "qualification",
        "qualifications",
        "education & training",
        "education and training"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "internship",
        "internships"
    ],

    "projects": [
        "projects",
        "project",
        "academic projects",
        "major projects",
        "personal projects"
    ],

    "certifications": [
        "certifications",
        "certification",
        "certificate",
        "certificates",
        "licenses",
        "training"
    ]
}


# -----------------------------------------------------
# Generic Section Extractor
# -----------------------------------------------------

def extract_section(text, section):

    text = text.replace("\r", "")

    aliases = SECTION_HEADINGS.get(section.lower(), [section])

    all_headings = []

    for values in SECTION_HEADINGS.values():
        all_headings.extend(values)

    for heading in aliases:

        pattern = (
            rf"{heading}\s*[:\-]?\s*\n?"
            rf"(.*?)"
            rf"(?=\n\s*(?:{'|'.join(all_headings)})\s*[:\-]?\s*$|\Z)"
        )

        match = re.search(
            pattern,
            text,
            flags=re.IGNORECASE | re.DOTALL | re.MULTILINE
        )

        if match:

            section_text = match.group(1).strip()

            if section_text:

                return section_text

    return "Not Found"