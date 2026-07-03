from PyPDF2 import PdfReader
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import pandas as pd

# Load .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found in .env file")
    st.stop()

# Groq Client
client = Groq(api_key=api_key)

# Title
st.title("📄 AI Resume Reviewer")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

if uploaded_file is not None:
    pdf = PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    st.subheader("Resume Text")
    st.write(resume_text)

    if st.button("Analyze Resume"):
        prompt = f"""
You are an expert HR Resume Reviewer.

Analyze this resume:

{resume_text}

Give review:

1. Overall Score
2. Skills
3. Missing Skills
4. Strengths
5. Weaknesses
6. Suggestions
"""

        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            review = response.choices[0].message.content

            st.subheader("AI Review")
            st.write(review)

            # Dashboard
            st.header("📊 Resume Dashboard")

            # Demo scores
            resume_score = 75
            technical = 80
            communication = 70
            leadership = 85

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Resume Score", f"{resume_score}/100")

            with col2:
                st.metric("Technical Skills", f"{technical}%")

            with col3:
                st.metric("Communication", f"{communication}%")

            st.subheader("Progress")

            st.write("📄 Resume Score")
            st.progress(resume_score)

            st.write("💻 Technical Skills")
            st.progress(technical)

            st.write("🗣 Communication")
            st.progress(communication)

            st.write("👨‍💼 Leadership")
            st.progress(leadership)

            chart = pd.DataFrame({
                "Category": ["Technical", "Communication", "Leadership"],
                "Score": [technical, communication, leadership]
            })

            st.subheader("📊 Skills Analysis")
            st.bar_chart(chart.set_index("Category"))

        except Exception as e:
            st.error(f"Error: {e}")