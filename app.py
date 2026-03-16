import streamlit as st
from resume_parser import extract_resume_text
from job_matcher import compute_match

st.title("AI Resume Analyer")

resume_file=st.file_uploader("Upload resume pdf")

job_description= st.text_area("paste job description")

if st.button("analyze"):

    resume_text= extract_resume_text(resume_file)

    score=compute_match(
        resume_text,
        job_description
    )

    st.subheader("Match Score")
    st.write(round(score*100,2), "%")