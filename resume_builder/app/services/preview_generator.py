import streamlit as st

def generate_preview_markdown(user_data: dict, template: str) -> str:
    """
    Generates a styled markdown string for a given template using the user's actual data.
    Uses inline HTML and CSS to approximate the look of the final PDF.
    """

    # --- Extract user data, with fallbacks for empty fields ---
    info = user_data.get('personal_info', {})
    name = info.get('name') or "John Doe"
    profession = "Software Engineer" # Profession is not a field in the new UI, so we use a placeholder.
    summary = info.get('summary') or "A highly skilled and motivated professional..."

    # Format work experience
    experience_list = user_data.get('work_experience', [])
    if experience_list:
        experience = "<br>".join([f"**{exp.get('title', 'Job Title')}** at {exp.get('company', 'Company')}<br>{exp.get('description', 'Description')}" for exp in experience_list])
    else:
        experience = "Lead Developer at Tech Solutions Inc.<br>- Led a team of 5 engineers..."

    # Format education
    education_list = user_data.get('education', [])
    if education_list:
        education = "<br>".join([f"**{edu.get('degree', 'Degree')}**, {edu.get('institution', 'Institution')}" for edu in education_list])
    else:
        education = "**B.S. in Computer Science**, University of Technology"

    # Format skills
    skills_list = user_data.get('skills', [])
    skills = ", ".join(skills_list) or "Python, JavaScript, React, AWS, Docker"


    # --- Return template-specific markdown ---
    if template == "Classic":
        return f"""
        <div style="font-family: serif; border: 1px solid #ddd; padding: 15px; border-radius: 5px; background-color: #f9f9f9; height: 350px; overflow: auto;">
            <h3 style="text-align: center; font-weight: bold; margin-bottom: 5px;">{name}</h3>
            <p style="text-align: center; font-style: italic; margin-top: 0px;">{profession}</p>
            <hr>
            <h4 style="font-weight: bold;">Summary</h4>
            <p style="font-size: 12px;">{summary}</p>
            <h4 style="font-weight: bold;">Experience</h4>
            <p style="font-size: 12px;">{experience}</p>
            <h4 style="font-weight: bold;">Education</h4>
            <p style="font-size: 12px;">{education}</p>
            <h4 style="font-weight: bold;">Skills</h4>
            <p style="font-size: 12px;">{skills}</p>
        </div>
        """

    elif template == "Modern":
        return f"""
        <div style="font-family: sans-serif; border: 1px solid #ddd; padding: 15px; border-radius: 5px; background-color: #f9f9f9; height: 350px; overflow: auto;">
            <h3 style="text-align: center; color: #003366; font-weight: bold; margin-bottom: 5px;">{name}</h3>
            <p style="text-align: center; color: #555; margin-top: 0px;">{profession}</p>
            <br>
            <h4 style="color: #003366; border-bottom: 2px solid #003366; padding-bottom: 5px;">Summary</h4>
            <p style="font-size: 13px;">{summary}</p>
            <h4 style="color: #003366; border-bottom: 2px solid #003366; padding-bottom: 5px;">Experience</h4>
            <p style="font-size: 13px;">{experience}</p>
            <h4 style="color: #003366; border-bottom: 2px solid #003366; padding-bottom: 5px;">Education</h4>
            <p style="font-size: 13px;">{education}</p>
            <h4 style="color: #003366; border-bottom: 2px solid #003366; padding-bottom: 5px;">Skills</h4>
            <p style="font-size: 13px;">{skills}</p>
        </div>
        """

    else:  # Default template
        return f"""
        <div style="font-family: sans-serif; border: 1px solid #ddd; padding: 15px; border-radius: 5px; background-color: #f9f9f9; height: 350px; overflow: auto;">
            <h3 style="font-weight: bold; margin-bottom: 5px;">{name}</h3>
            <p style="font-style: italic; margin-top: 0px;">{profession}</p>
            <br>
            <h4 style="font-weight: bold;">Summary</h4>
            <p style="font-size: 13px;">{summary}</p>
            <h4 style="font-weight: bold;">Experience</h4>
            <p style="font-size: 13px;">{experience}</p>
            <h4 style="font-weight: bold;">Education</h4>
            <p style="font-size: 13px;">{education}</p>
            <h4 style="font-weight: bold;">Skills</h4>
            <p style="font-size: 13px;">{skills}</p>
        </div>
        """