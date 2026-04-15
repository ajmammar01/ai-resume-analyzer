from openai import OpenAI 
import os
from dotenv import load_dotenv
import json

load_dotenv()
client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

resume_text=input('Enter your resume:\n')
job_description=input('Enter the job description:\n')

def get_match_score(resume, job_description):
    response=client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[
            {
                'role': 'system',
                'content': 'You are a resume analyzer. Always return a JSON object with: match_score, missing_keywords, suggestions.'
            },
            {
                'role': 'user',
                'content': f"Resume: {resume}\n job: {job_description}"           
            }],
        temperature=0
    )

    content = response.choices[0].message.content.strip()

    # Remove markdown formatting if present
    if content.startswith("```"):
        content = content.split("```")[1]
        content = content.replace("json", "").strip()

    try:
        return json.loads(content)
    except:
        print("Error: response not valid JSON")
        print(content)
        return None


result = get_match_score(resume_text, job_description)
print(result)