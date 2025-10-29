import streamlit as st
import os
from utils.text_extraction import extract_text
from utils.preprocessing import clean_text
from utils.similarity import ats_score

# Page configuration
st.set_page_config(page_title="AI Resume Screening", layout="wide")
st.title("🤖 AI Resume Screening App (ATS Simulation)")

# Sidebar: Job Description
st.sidebar.header("Job Description")
job_description = st.sidebar.text_area(
    "Paste Job Description Here", height=200,
    help="Enter job description keywords and required skills."
)

# Upload resumes
uploaded_files = st.file_uploader(
    "Upload Candidate Resumes (PDF or DOCX)",
    accept_multiple_files=True,
    type=["pdf", "docx"]
)

# Analyze button
if st.button("Analyze"):
    if not job_description:
        st.warning("⚠️ Enter a job description first.")
    elif not uploaded_files:
        st.warning("⚠️ Upload at least one resume.")
    else:
        st.subheader("📄 Resume ATS Scores & Missing Keywords")

        # Temporary folder for uploaded resumes
        os.makedirs("temp_uploads", exist_ok=True)

        for file in uploaded_files:
            file_path = os.path.join("temp_uploads", file.name)
            with open(file_path, "wb") as f:
                f.write(file.getbuffer())
            try:
                # Extract and clean resume text
                resume_text = extract_text(file_path)

                # Calculate ATS score and missing keywords
                score, missing = ats_score(job_description, resume_text)

                # Set color based on score
                if score >= 75:
                    color = "green"
                elif score >= 50:
                    color = "orange"
                else:
                    color = "red"

                # Display ATS score with color
                st.markdown(
                    f"**{file.name}** → ATS Score: "
                    f"<span style='color:{color};font-weight:bold'>{score}%</span>",
                    unsafe_allow_html=True
                )

                # Display missing keywords
                if missing:
                    st.markdown(f"Missing Keywords: {', '.join(missing)}")
                else:
                    st.markdown("✅ All keywords matched!")

            except Exception as e:
                st.error(f"Error reading {file.name}: {e}")
