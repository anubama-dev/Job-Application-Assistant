from groq import Groq
from datetime import datetime

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

my_skills = "Java, Spring Boot, REST APIs, Redis, Feign Client, Microservices, Git"

def analyze_job(job_description):
    prompt = f"""
    You are a Job Application Assistant.
    
    Candidate Skills: {my_skills}
    
    Job Description: {job_description}
    
    Do the following and use these EXACT section headers:
    
    ## SKILLS REQUIRED
    (list skills from JD)
    
    ## SKILL MATCH
    (what matches, what's missing)
    
    ## RESUME TIPS
    (what to highlight)
    
    ## MATCH SCORE
    (give a % match score like "Match Score: 78%")
    
    ## COLD EMAIL
    (write the cold email)
    
    Important rules:
    - Only mention skills directly relevant to the JD
    - Do not suggest alternative technologies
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

def save_output(job_number, result):
    filename = f"job_analysis_{job_number}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write(result)
    print(f"\n✅ Saved to {filename}")

def main():
    print("🤖 Job Application Assistant")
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
        
        result = analyze_job(job_desc)
        print(result)
        print("=" * 40)
        
        save_output(job_number, result)
        
        another = input("\n🔄 Analyze another JD? (yes/no): ")
        if another.lower() != "yes":
            print("\n👋 Good luck with your applications Anu!")
            break
        
        job_number += 1

main()