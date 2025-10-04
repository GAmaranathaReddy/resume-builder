from . import llm_integration

def create_resume(user_data: dict) -> str:
    """
    Orchestrates the resume generation process.
    """
    # For now, this is a simple pass-through.
    # In a more complex app, this could involve more steps
    # like data validation, cleaning, or multiple AI calls.

    resume_content = llm_integration.generate_resume_content(user_data)
    return resume_content