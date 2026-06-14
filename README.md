markdown# 🤖 Job Application Assistant

An AI-powered agentic application that helps job seekers analyze job descriptions, match their skills, identify learning gaps, and generate professional cold emails to recruiters — all automatically.

## 🚀 What it does

- 📄 **Resume Parser** — Upload your resume PDF and it automatically extracts your skills
- 🔍 **JD Analyzer** — Paste any job description and get instant analysis
- ✅ **Skill Matcher** — Compares your skills vs what the company wants
- 📊 **Match Score** — Gives a % match score for each job
- 📚 **Learning Roadmap** — Tells you exactly what to learn next based on skill gaps
- 📧 **Cold Email Generator** — Writes a personalized professional email to the recruiter

## 🛠️ Tech Stack

- **Python 3.12**
- **Groq API** — Fast LLM inference
- **Meta Llama 3.3 70B** — The AI brain
- **pdfplumber** — Resume PDF parsing
- **python-dotenv** — Secure API key management

## ⚙️ How to Run

1. Clone the repo
git clone https://github.com/anubama-dev/Job-Application-Assistant.git

2. Install dependencies
pip install groq pdfplumber python-dotenv

3. Create a `.env` file
GROQ_API_KEY=your_groq_api_key_here

4. Run the agent
python main_agent.py

## 💡 How it works

This is an **Agentic AI** application — instead of just answering one question, it breaks down a complex task into multiple steps and executes them automatically:

1. Reads and parses your resume using pdfplumber
2. Extracts your skills using LLM
3. Analyzes the job description
4. Compares skills and generates match score
5. Identifies learning gaps and suggests next steps
6. Generates a personalized cold email

All powered by **Meta's Llama 3.3 70B** model via **Groq's ultra-fast inference API**.

## 🔐 Security

- API keys are stored in `.env` file
- `.env` is excluded from version control via `.gitignore`
- Never hardcode secrets in source code

## 👩‍💻 Author

Built by **Anu** — Backend Developer exploring Agentic AI