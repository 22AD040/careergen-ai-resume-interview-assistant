import streamlit as st
from chains.resume_chain import get_resume_chain
from chains.interview_chain import get_interview_chain
from chains.answer_improver import get_answer_chain
from utils.parser import parse_resume
from dotenv import load_dotenv
import os
import re

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

import pdfplumber


load_dotenv(".env")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("❌ GOOGLE_API_KEY not found! Fix .env")
    st.stop()


if "questions" not in st.session_state:
    st.session_state.questions = []

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "improved" not in st.session_state:
    st.session_state.improved = {}


st.markdown("""
<style>
h1, h2, h3 {font-family: 'Segoe UI';}
.section {
    padding: 10px;
    border-radius: 10px;
    background-color: #f5f7fa;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="CareerGen AI", layout="centered")



def ats_score(resume):
    keywords = ["Python", "LangChain", "AI", "LLM", "Project", "Experience"]
    score = sum(1 for k in keywords if k.lower() in resume.lower())
    return min(100, int((score / len(keywords)) * 100))


def generate_pdf(text):
    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    file_path = "outputs/resume.pdf"

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    content = []

    for line in text.split("\n"):
        if line.strip() in ["SKILLS", "EXPERIENCE", "PROJECTS", "EDUCATION"]:
            content.append(Paragraph(f"<b>{line}</b>", styles["Heading2"]))
        else:
            content.append(Paragraph(line, styles["Normal"]))
        content.append(Spacer(1, 8))

    doc.build(content)
    return file_path



st.title("💼 CareerGen AI – Resume + Interview Assistant")
st.markdown("---")


st.header("👤 Basic Information")

name = st.text_input("Full Name")
email = st.text_input("Email")
role = st.text_input("Target Role")

linkedin = st.text_input("LinkedIn (optional)")
github = st.text_input("GitHub (optional)")

skills = st.text_area("🛠 Skills")

st.header("💼 Projects")
projects = st.text_area("Describe your projects")

st.header("🏢 Experience")
experience = st.text_area("Describe your experience")

st.markdown("---")



if st.button("🚀 Generate Resume"):

    if not name or not role:
        st.warning("⚠️ Fill required fields")
    else:
        with st.spinner("Generating..."):

            data = f"""
            Name: {name}
            Email: {email}
            LinkedIn: {linkedin}
            GitHub: {github}
            Role: {role}
            Skills: {skills}
            Projects: {projects}
            Experience: {experience}
            """

            try:
                chain = get_resume_chain()
                resume_text = chain(data)

                st.success("✅ Resume Generated!")

                st.subheader("📄 Structured Resume")

                for line in resume_text.split("\n"):
                    line = line.strip()

                    if not line:
                        continue

                    # ✅ FIXED HEADING LOGIC
                    if line in ["SKILLS", "EXPERIENCE", "PROJECTS", "EDUCATION"]:
                        st.markdown(f"### {line}")

                    elif line.startswith("•"):
                        st.markdown(f"- {line[1:].strip()}")

                    else:
                        st.write(line)

               
                score = ats_score(resume_text)
                st.subheader("📊 ATS Score")
                st.progress(score)
                st.write(f"**{score}% Match**")

                pdf_path = generate_pdf(resume_text)

                with open(pdf_path, "rb") as f:
                    st.download_button("📥 Download Resume", f, "CareerGen_Resume.pdf")

            except Exception as e:
                st.error(str(e))

st.markdown("---")



st.header("🎤 Mock Interview")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

resume_input = ""

if uploaded_file:
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            txt = page.extract_text()
            if txt:
                resume_input += txt

    st.success("✅ Resume uploaded")


if st.button("Generate Interview Questions"):
    if not resume_input:
        st.warning("Upload resume first")
    else:
        with st.spinner("Generating questions..."):

            chain = get_interview_chain()
            questions_text = chain(resume_input)

            questions = re.findall(r"\d+\.\s*(.*)", questions_text)
            st.session_state.questions = questions[:12]

for i, q in enumerate(st.session_state.questions):

    st.markdown(f"### ❓ Q{i+1}. {q}")

    ans_key = f"ans_{i}"
    imp_key = f"imp_{i}"

    user_answer = st.text_area("Your Answer", key=ans_key)

    if st.button(f"✨ Improve Answer {i+1}", key=f"btn_{i}"):

        if user_answer:
            chain = get_answer_chain()
            improved = chain(user_answer)

            st.session_state.improved[imp_key] = improved

    if imp_key in st.session_state.improved:
        st.success("✨ Improved Answer")
        st.write(st.session_state.improved[imp_key])

st.markdown("---")

st.caption("🚀 Built with Gemini 2.5 + Streamlit")