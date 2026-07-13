import streamlit as st

def load_css():

    with open("assets/style.css") as f:

        st.markdown(f"<style>{f.read()}</style>",
                    unsafe_allow_html=True)

load_css()

from utils.pdf_extractor import extract_text_from_pdf
from utils.resume_validator import is_resume
from utils.prediction import predict_resume_category

from utils.info_extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_linkedin,
    extract_github
)

from utils.skill_extractor import extract_skills
from utils.section_extractor import extract_section
from utils.resume_score import calculate_resume_score
from utils.ats_calculator import calculate_ats_score

# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------

with st.sidebar:

    st.title("🤖 AI Resume Screening")

    st.markdown("---")

    st.subheader("Project Features")

    st.success("Resume Classification")

    st.success("Resume Score")

    st.success("ATS Matching")

    st.success("Skill Extraction")

    st.success("Information Extraction")

    st.markdown("---")

    st.info("Developed by\n\n**Madhumita Dutta**")


# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown("""

<div class="hero">

<h1>🤖 AI Resume Screening System</h1>

<p>
Upload • Analyze • ATS Match • Skill Analysis • Resume Intelligence
</p>

</div>

""", unsafe_allow_html=True)

st.divider()

# -------------------------------------------------
# FILE UPLOADER
# -------------------------------------------------

uploaded_file = st.file_uploader(
    "📤 Drag & Drop your Resume here or Click to Browse",
    type=["pdf"]
)

# -------------------------------------------------
# IF FILE IS UPLOADED
# -------------------------------------------------

if uploaded_file is not None:

    st.success("✅ Resume Uploaded Successfully!")

    st.write("### File Details")

    st.write("**File Name:**", uploaded_file.name)
    st.write("**File Type:**", uploaded_file.type)
    st.write("**File Size:**", round(uploaded_file.size/1024,2), "KB")
    
    
# ---------------------------------------
# Extract Resume Text
# ---------------------------------------

if uploaded_file is not None:

    resume_text = extract_text_from_pdf(uploaded_file)
    name = extract_name(resume_text)
    skills = extract_skills(resume_text)
    

# -------------------------------------------------
# Resume Validation
# -------------------------------------------------

    if not is_resume(resume_text):

        st.error("❌ The uploaded document does not appear to be a resume.")
        st.stop()
    
# # ---------------------------------------
# # Predict Resume Category
# # ---------------------------------------

#     predicted_category = predict_resume_category(resume_text)

#     st.divider()

#     st.subheader("📊 Resume Dashboard")
#     col1, col2 = st.columns(2)
#     with col1:
#         st.metric(
#             label="🎯 Predicted Category",
#             value=predicted_category
#         )
#     with col2:
#         st.metric(
#             label="📈 Resume Score",
#             value=f"{score}/100"
#         )
    
        
    with st.expander("📄 View Extracted Resume"):

            st.text_area(
                "Resume Content",
                resume_text,
                height=300
            )
    
  
# ---------------------------------------
# Candidate Information
# ---------------------------------------
    education = extract_section(resume_text, "education")
    experience = extract_section(resume_text, "experience")
    projects = extract_section(resume_text, "projects")
    certifications = extract_section(resume_text, "certifications")
    email = extract_email(resume_text)
    phone = extract_phone(resume_text)
    linkedin = extract_linkedin(resume_text)
    github = extract_github(resume_text)

    st.divider()

    st.subheader("👤 Candidate Information")
    left, right = st.columns(2)

    with left:

        st.info(f"👤 Name\n\n{name}")
        st.info(f"📧 Email\n\n{email}")
        st.info(f"📱 Phone\n\n{phone}")

    with right:

        st.info(f"🔗 LinkedIn\n\n{linkedin}")
        st.info(f"🐙 GitHub\n\n{github}")
        st.divider()
    


    st.subheader("🎓 Education")

    if education != "Not Found":

        with st.expander("View Education", expanded=True):
            st.write(education)

    else:
        st.info("Education section not found.")
            
        
    st.divider()

    st.subheader("💼 Experience")

    if experience != "Not Found":

        st.text_area(
            "",
            experience,
            height=170
        )
    else:
        st.warning("Experience not found.")  


    st.subheader("💻 Technical Skills")

    if skills:

        cols = st.columns(3)

        skills = sorted(set(skills))
        skills_html = ""

        for skill in skills:
            skills_html += f'<span class="skill">{skill}</span>'

        st.markdown(skills_html, unsafe_allow_html=True)

    else:

        st.warning("No technical skills detected.")
        
# Extract information

    name = extract_name(resume_text)
    email = extract_email(resume_text)
    phone = extract_phone(resume_text)
    linkedin = extract_linkedin(resume_text)
    github = extract_github(resume_text)

    skills = extract_skills(resume_text)

    education = extract_section(resume_text, "education")
    experience = extract_section(resume_text, "experience")

# -------------------------------
# Calculate Resume Score
# -------------------------------

    score, feedback = calculate_resume_score(
        name,
        email,
        phone,
        linkedin,
        github,
        education,
        experience,
        skills
    )


# ---------------------------------------
# Predict Resume Category
# ---------------------------------------

    predicted_category = predict_resume_category(resume_text)

    st.divider()

    st.subheader("📊 Resume Dashboard")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            label="🎯 Predicted Category",
            value=predicted_category
        )
    with col2:
        st.metric(
            label="📈 Resume Score",
            value=f"{score}/100"
        )
        
        
# -------------------------------
# Display Resume Score
# -------------------------------

    st.subheader("📊 Resume Score")

    st.progress(score / 100)

    st.metric(
        "Overall Resume Score",
        f"{score}/100"
    )
    
    st.subheader("💡 Suggestions")
    if feedback:

        for tip in feedback:
            st.warning(tip)

    else:
        st.success("Excellent Resume! No major improvements needed.")


    st.divider()

    st.subheader("📝 Job Description")

    job_description = st.text_area(
        "Paste the Job Description",
        height=250,
        placeholder="""
    Example:

    Looking for a Python Developer with
    Machine Learning,
    SQL,
    TensorFlow,
    Pandas,
    Git,
    Docker,
    AWS
    """
    )
    
    if job_description.strip():
        ats_score, matched_skills, missing_skills = calculate_ats_score(
            job_description,
            skills
        )
        
        st.divider()

        st.subheader("📊 ATS Match Score")
        st.progress(ats_score / 100)
        
        if ats_score >= 80:
            st.success(f"🏆 ATS Score : {ats_score}%")

        elif ats_score >= 60:
            st.warning(f"👍 ATS Score : {ats_score}%")

        else:
            st.error(f"⚠ ATS Score : {ats_score}%")
        
        
        st.subheader("✅ Matched Skills")

        if matched_skills:

            cols = st.columns(3)
            for i, skill in enumerate(matched_skills):
                cols[i % 3].success(skill)

        else:
            st.warning("No matching skills found.")
            
            st.subheader("❌ Missing Skills")

        if missing_skills:
            cols = st.columns(3)
            for i, skill in enumerate(missing_skills):
                cols[i % 3].error(skill)
        else:
            st.success("Excellent! All extracted skills match the Job Description.")
        
            
        st.subheader("💡 ATS Suggestions")
        if missing_skills:
            st.warning(
                "Consider adding these skills if they genuinely reflect your experience:"
            )
            for skill in missing_skills:
                st.write("•", skill)
        else:
            st.success(
                "Your resume aligns well with the provided Job Description."
            )
     
     
            
st.markdown("""
---

<center>

Developed with ❤️ using

**Python • Streamlit • Machine Learning • Scikit-Learn**

<br><br>

© 2026 Madhumita Dutta

</center>

""", unsafe_allow_html=True)            