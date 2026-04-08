import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader
import re

# 1. Streamlit UI (Must be the first Streamlit command)
st.set_page_config(page_title="AI Resume Transformer", layout="wide")

# 1. Setup Gemini API
genai.configure(api_key="AIzaSyAbXOuWAY-u3P8eF23JhQhNNFwcocP1iXs")
model = genai.GenerativeModel('gemini-2.5-flash')

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content
    return text.strip()

def extract_keywords(text):
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    return list(set(words))

def calculate_ats_score(resume_text, job_description):
    resume_words = set(extract_keywords(resume_text))
    job_words = set(extract_keywords(job_description))

    if not job_words:
        return 0, [], []

    matched = resume_words & job_words
    missing = job_words - resume_words

    score = int((len(matched) / len(job_words)) * 100)

    return score, list(matched)[:15], list(missing)[:15]

def generate_new_resume(old_resume_text, target_job):
    prompt = f"""
    You are a professional resume writer. 
    Task: Rewrite the 'Old Resume' to align perfectly with the 'Target Job Description'.
    
    Guidelines:
    - Highlight transferable skills.
    - Use strong action verbs (e.g., 'Spearheaded', 'Optimized').
    - Maintain a professional, ATS-friendly structure.
    - If the user has gaps, focus on achievements and skills.
    
    Old Resume:
    {old_resume_text}
    
    Target Job Description:
    {target_job}
    
    Return the rewritten resume in a clean Markdown format.
    """
    response = model.generate_content(prompt)
    return response.text

st.title("AI Resume Transformer")
st.subheader("Turn your old experience into your new career.")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload your Old Resume (PDF)", type="pdf")
    job_description = st.text_area("Paste the Target Job Description here:", height=300)

if st.button("Generate New Resume"):
    if uploaded_file and job_description:
        with st.spinner("Analyzing and rewriting..."):
            
            old_resume_text = extract_text_from_pdf(uploaded_file)
            
            new_resume = generate_new_resume(old_resume_text, job_description)
            
            score, matched, missing = calculate_ats_score(new_resume, job_description)
            
            with col2:
                st.success("✅ Done! Here is your updated resume:")
                
                st.markdown("### Optimized Resume")
                st.markdown(new_resume)
                st.download_button("Download as Text", new_resume, file_name="new_resume.md")
                
                st.markdown("---")
                
                st.markdown("### ATS Score")
                st.progress(score)
                st.write(f"### {score}/100")
                
                st.markdown("### Matched Keywords")
                st.write(", ".join(matched) if matched else "None")
                
                st.markdown("### Missing Keywords")
                st.write(", ".join(missing) if missing else "None")
                
                st.markdown("### Suggestions")
                if score < 50:
                    st.error("Add more relevant skills & keywords!")
                elif score < 75:
                    st.warning("Good, but can improve further.")
                else:
                    st.success("Excellent ATS score!")

    else:
        st.error("Please upload a resume and provide a job description.")
