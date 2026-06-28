import os
import pdfplumber
from groq import Groq
from ddgs import DDGS
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Tool 1 - Read resume
def read_resume(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

# Tool 2 - Extract skills from resume
def extract_skills(resume_text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Extract only skills from resume as comma separated list. Nothing else."},
            {"role": "user", "content": resume_text}
        ]
    )
    return response.choices[0].message.content

# Tool 3 - Search company
def search_company(company_name, role):
    query = f"{company_name} {role} required skills interview experience 2025 2026"
    print(f"\n🔍 Searching what {company_name} looks for in {role}...\n")
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append(r['body'])
    return "\n".join(results)

# Tool 4 - Full analysis
def analyze(company_name, role, job_description, my_skills, company_research):
    prompt = f"""
    You are an expert Job Application Assistant.
    
    Candidate Skills: {my_skills}
    
    Company: {company_name}
    Role: {role}
    
    Job Description: {job_description}
    
    Company Research (what this company looks for):
    {company_research}
    
    Do the following with EXACT section headers:
    
    ## ABOUT THE COMPANY
    (based on research, what does {company_name} look for in {role})
    
    ## SKILLS REQUIRED
    (list skills from JD + company research combined)
    
    ## SKILL MATCH
    (what matches, what's missing)
    
    ## MATCH SCORE
    (give % match score like "Match Score: 78%")
    
    ## WHAT TO LEARN NEXT
    (prioritized learning roadmap based on gaps)
    
    ## RESUME TIPS
    (what to highlight for THIS specific company)
    
    ## COLD EMAIL
    (write highly personalized email mentioning {company_name} specifically)
    
    Rules:
    - Be specific to {company_name} culture and expectations
    - Only mention relevant skills
    - Make email sound genuine and researched
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert job application assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

def save_output(company, role, result):
    filename = f"{company}_{role}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filename = filename.replace(" ", "_")
    with open(filename, "w") as f:
        f.write(result)
    print(f"\n✅ Saved to {filename}")

def main():
    print("🤖 Job Application Assistant — Level 2")
    print("=" * 40)
    
    file_path = input("Enter your resume PDF path:\n")
    if not file_path.strip():
        print("⚠️ No resume path entered!")
        return
    
    print("\n⏳ Reading your resume...")
    resume_text = read_resume(file_path)
    
    print("⏳ Extracting your skills...")
    my_skills = extract_skills(resume_text)
    print(f"\n✅ Your skills: {my_skills}")
    
    job_number = 1
    
    while True:
        print(f"\n📋 Job #{job_number}")
        company = input("Enter company name: ")
        role = input("Enter role: ")
        
        company_research = search_company(company, role)
        
        print("Paste the Job Description (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        
        job_desc = "\n".join(lines)
        
        if not job_desc.strip():
            print("\n⚠️ No JD entered!")
            continue
        
        print("\n⏳ Analyzing...\n")
        print("=" * 40)
        
        result = analyze(company, role, job_desc, my_skills, company_research)
        print(result)
        print("=" * 40)
        
        save_output(company, role, result)
        
        another = input("\n🔄 Analyze another job? (yes/no): ")
        if another.lower() != "yes":
            print("\n👋 Good luck Anu! 🔥")
            break
        
        job_number += 1

try:
    main()
except Exception as e:
    print(f"Error: {e}")