import os
from dotenv import load_dotenv
import pdfplumber
from groq import Groq
from datetime import datetime

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Step 1 - Read resume
def read_resume(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

# Step 2 - Extract skills from resume
def extract_skills(resume_text):
    prompt = f"""
    Read this resume and extract ONLY the skills as a simple comma separated list.
    Nothing else — just the skills.
    
    Resume:
    {resume_text}
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a resume parser. Return only skills as comma separated list."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content

# Step 3 - Analyze JD against extracted skills
def analyze_job(job_description, my_skills):
    prompt = f"""
    You are a Job Application Assistant.
    
    Candidate Skills: {my_skills}
    
    Job Description: {job_description}
    
    Do the following and use these EXACT section headers:
    
    ## SKILLS REQUIRED
    (list skills from JD)
    
    ## SKILL MATCH
    (what matches, what's missing)
    
    ## MATCH SCORE
    (give a % match score like "Match Score: 78%")
    
    ## WHAT TO LEARN NEXT
    (based on missing skills, what should candidate learn and in what order)
    
    ## RESUME TIPS
    (what to highlight based on candidate's actual skills)
    
    ## COLD EMAIL
    (write a highly personalized professional email to recruiter)
    
    Important rules:
    - Only mention skills directly relevant to the JD
    - Do not suggest alternative technologies
    - Make the email sound confident and personalized
    - Keep the email concise and professional
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful job application assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content

# Step 4 - Save output
def save_output(job_number, result):
    filename = f"job_analysis_{job_number}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write(result)
    print(f"\n✅ Saved to {filename}")

def main():
    print("🤖 Job Application Assistant")
    print("=" * 40)
    
    # Read resume once
    file_path = input("Enter your resume PDF path:\n")
    
    if not file_path.strip():
        print("⚠️ No resume path entered!")
        return
    
    print("\n⏳ Reading your resume...\n")
    resume_text = read_resume(file_path)
    
    print("⏳ Extracting your skills...\n")
    my_skills = extract_skills(resume_text)
    
    print("✅ Skills extracted:")
    print(my_skills)
    print("=" * 40)
    
    job_number = 1
    
    while True:
        print(f"\n📋 Job #{job_number}")
        print("Paste the Job Description (press Enter twice when done):")
        
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        
        job_desc = "\n".join(lines)
        
        if not job_desc.strip():
            print("\n⚠️ No JD entered! Please paste a job description.")
            continue
        
        print("\n⏳ Analyzing...\n")
        print("=" * 40)
        
        result = analyze_job(job_desc, my_skills)
        print(result)
        print("=" * 40)
        
        save_output(job_number, result)
        
        another = input("\n🔄 Analyze another JD? (yes/no): ")
        if another.lower() != "yes":
            print("\n👋 Good luck Harshini! 🔥")
            break
        
        job_number += 1

main()