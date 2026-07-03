# AI Resume Reviewer

AI Resume Reviewer is a Streamlit-based mini project that analyzes uploaded PDF resumes using the Groq API and provides intelligent feedback on resume quality, skills, strengths, weaknesses, and suggestions for improvement.

---

## Features

- Upload Resume PDF
- Extract Resume Text
- AI-based Resume Review
- Dashboard with Resume Metrics
- Skills Analysis Chart
- Simple and User-Friendly Interface

---

## Technologies Used

- Python
- Streamlit
- PyPDF2
- Groq API
- python-dotenv
- pandas

---

## How It Works

1. User uploads a resume in PDF format.
2. The application extracts text from the uploaded PDF.
3. The extracted resume content is sent to the Groq API.
4. The AI model analyzes the resume and generates:
   - Overall Score
   - Skills
   - Missing Skills
   - Strengths
   - Weaknesses
   - Suggestions
5. The app displays the AI review along with a simple dashboard and chart.

---

## Project Setup

### 1. Clone the repository
```bash
git clone https://github.com/reddiminookeswari-sudo/AI_Resume_Reviewer1.git
cd AI_Resume_Reviewer1
