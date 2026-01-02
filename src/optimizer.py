import openai
from pathlib import Path
from .config import OPENAI_API_KEY, MODEL, TEMPERATURE

openai.api_key = OPENAI_API_KEY

def read_file(file_path):
    return Path(file_path).read_text()

def optimize_resume(resume_md, job_description):
    prompt = f"""I have a resume formatted in Markdown and a job description. \
Please adapt my resume to better align with the job requirements while \
maintaining a professional tone. Tailor my skills, experiences, and \
achievements to highlight the most relevant points for the position. \
Ensure that my resume still reflects my unique qualifications and strengths \
but emphasizes the skills and experiences that match the job description.

### Here is my resume in Markdown:
{resume_md}

### Here is the job description:
{job_description}

Please modify the resume to:
- Use keywords and phrases from the job description.
- Adjust the bullet points under each role to emphasize relevant skills and achievements.
- Make sure my experiences are presented in a way that matches the required qualifications.
- Maintain clarity, conciseness, and professionalism throughout.

Return the updated resume in Markdown format.
"""

    response = openai.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=TEMPERATURE
    )

    return response.choices[0].message.content
