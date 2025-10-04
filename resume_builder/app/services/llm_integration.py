import os
import requests
import json

# In a real application, this would be configured via environment variables
LLAMA_API_URL = os.environ.get("LLAMA_API_URL", "https://api.example.com/llama3.2-1b")
LLAMA_API_KEY = os.environ.get("LLAMA_API_KEY", "your-api-key")

def generate_resume_content(user_data: dict) -> str:
    """
    Calls a placeholder Llama3.2:1B model endpoint to generate resume content.
    This function is updated to handle the new nested data structure for education.
    """

    # --- Format the user data into a detailed prompt ---
    info = user_data.get('personal_info', {})
    work_experience = user_data.get('work_experience', [])
    education_list = user_data.get('education', [])
    skills = ", ".join(user_data.get('skills', []))

    # Build the work experience section for the prompt
    experience_str = ""
    for exp in work_experience:
        experience_str += f"- **{exp.get('title', 'N/A')}** at {exp.get('company', 'N/A')} ({exp.get('duration', 'N/A')})\n"
        experience_str += f"  {exp.get('description', 'N/A').replace('-', '  -')}\n"

    # Build the education section for the prompt
    education_str = ""
    for edu in education_list:
        education_str += f"- {edu.get('degree', 'N/A')} from {edu.get('institution', 'N/A')} ({edu.get('year', 'N/A')})\n"

    # In a real implementation, this prompt would be sent to the LLM API
    prompt = f"""
    Generate a professional resume based on the following details:
    - Name: {info.get('name', 'N/A')}
    - Email: {info.get('email', 'N/A')} | Phone: {info.get('phone', 'N/A')} | LinkedIn: {info.get('linkedin', 'N/A')}
    - Summary: {info.get('summary', 'N/A')}
    - Work Experience:\n{experience_str}
    - Education:\n{education_str}
    - Skills: {skills}
    """

    # --- Mocked response for development ---
    mock_resume = f"""
# {info.get('name', 'Your Name')}
## {info.get('email', 'your.email@example.com')} | {info.get('phone', '123-456-7890')} | {info.get('linkedin', 'linkedin.com/in/yourprofile')}

### Professional Summary
{info.get('summary', 'A brief summary of your professional background.')}

### Work Experience
"""
    for exp in work_experience:
        mock_resume += f"""
**{exp.get('title', 'Job Title')}** at {exp.get('company', 'Company Name')} ({exp.get('duration', 'Duration')})
{exp.get('description', 'Description of roles and responsibilities.')}
"""

    mock_resume += "\n### Education\n"
    for edu in education_list:
        mock_resume += f"""
**{edu.get('degree', 'Degree')}**, {edu.get('institution', 'Institution')} ({edu.get('year', 'Year')})
"""

    mock_resume += f"""
### Skills
{skills}
"""
    return mock_resume.strip()