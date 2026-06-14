import pdfplumber
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def read_resume(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_skills(resume_text):
    prompt = f"""
    You are a Resume Parser.
    
    Read this resume and extract the following:
    
    ## NAME
    (candidate's full name)
    
    ## SKILLS
    (list all technical skills mentioned)
    
    ## EXPERIENCE
    (list work experience with company and role)
    
    ## PROJECTS
    (list any projects mentioned)
    
    ## EDUCATION
    (education details)
    
    Resume:
    {resume_text}
    
    Important rules:
    - Only extract what is actually written in the resume
    - Do not assume or add anything extra
    - Be precise and concise
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert resume parser."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content

def main():
    print("📄 Resume Parser")
    print("=" * 40)
    file_path = input("Enter your resume PDF path:\n")
    
    print("\n⏳ Reading resume...\n")
    resume_text = read_resume(file_path)
    
    print("⏳ Extracting skills...\n")
    result = extract_skills(resume_text)
    
    print("=" * 40)
    print(result)
    print("=" * 40)

main()