import streamlit as st
from services import resume_generator, pdf_generator, preview_generator

def initialize_session_state():
    """Initializes the session state with a default structure."""
    if 'step' not in st.session_state:
        st.session_state.step = "Personal Info"

    if 'user_data' not in st.session_state:
        st.session_state.user_data = {
            "personal_info": {
                "name": "",
                "email": "",
                "phone": "",
                "linkedin": "",
                "summary": ""
            },
            "work_experience": [],
            "education": [],
            "skills": [],
            "template": "Default"
        }

def main():
    st.set_page_config(page_title="Resume Builder", layout="centered")
    st.title("AI-Powered Resume Builder")

    initialize_session_state()

    # --- Sidebar Navigation ---
    st.sidebar.title("Resume Sections")
    step_options = ["Personal Info", "Experience", "Education", "Skills", "Finalize & Download"]

    # Use a callback to update the step in session state
    def update_step():
        st.session_state.step = st.session_state.sidebar_selection

    st.sidebar.radio(
        "Go to",
        step_options,
        key="sidebar_selection",
        on_change=update_step,
        index=step_options.index(st.session_state.step)
    )

    # --- Page Content based on Step ---

    if st.session_state.step == "Personal Info":
        st.header("Personal Information")
        st.write("Let's start with the basics.")

        info = st.session_state.user_data['personal_info']
        info['name'] = st.text_input("Full Name", value=info.get('name', ''))

        col1, col2 = st.columns(2)
        with col1:
            info['email'] = st.text_input("Email", value=info.get('email', ''))
        with col2:
            info['phone'] = st.text_input("Phone Number", value=info.get('phone', ''))

        info['linkedin'] = st.text_input("LinkedIn Profile URL (Optional)", value=info.get('linkedin', ''))
        info['summary'] = st.text_area("Professional Summary", value=info.get('summary', ''), height=150)

        st.markdown("---")
        if st.button("Next: Experience"):
            st.session_state.step = "Experience"
            st.experimental_rerun()

    elif st.session_state.step == "Experience":
        st.header("Work Experience")
        st.write("Add your professional roles. You can add multiple entries.")

        if st.button("Add New Experience"):
            st.session_state.user_data['work_experience'].append({
                "title": "", "company": "", "duration": "", "description": ""
            })

        for i, experience in enumerate(st.session_state.user_data['work_experience']):
            st.markdown(f"---")
            st.subheader(f"Role #{i + 1}")

            experience['title'] = st.text_input("Job Title", value=experience.get('title', ''), key=f"title_{i}")
            experience['company'] = st.text_input("Company", value=experience.get('company', ''), key=f"company_{i}")
            experience['duration'] = st.text_input("Duration (e.g., 2020-Present)", value=experience.get('duration', ''), key=f"duration_{i}")
            experience['description'] = st.text_area("Description / Responsibilities", value=experience.get('description', ''), key=f"desc_{i}", help="Tip: Start each line with a hyphen (-) for a bulleted list.")

            if st.button("Remove This Role", key=f"remove_{i}"):
                st.session_state.user_data['work_experience'].pop(i)
                st.experimental_rerun()

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Back"):
                st.session_state.step = "Personal Info"
                st.experimental_rerun()
        with col2:
            if st.button("Next: Education"):
                st.session_state.step = "Education"
                st.experimental_rerun()

    elif st.session_state.step == "Education":
        st.header("Education")
        st.write("Add your educational qualifications. You can add multiple entries.")

        if st.button("Add New Education"):
            st.session_state.user_data['education'].append({
                "degree": "", "institution": "", "year": ""
            })

        for i, edu in enumerate(st.session_state.user_data['education']):
            st.markdown(f"---")
            st.subheader(f"Qualification #{i + 1}")

            edu['degree'] = st.text_input("Degree (e.g., B.S. in Computer Science)", value=edu.get('degree', ''), key=f"degree_{i}")
            edu['institution'] = st.text_input("Institution", value=edu.get('institution', ''), key=f"institution_{i}")
            edu['year'] = st.text_input("Year of Graduation", value=edu.get('year', ''), key=f"year_{i}")

            if st.button("Remove This Qualification", key=f"remove_edu_{i}"):
                st.session_state.user_data['education'].pop(i)
                st.experimental_rerun()

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Back"):
                st.session_state.step = "Experience"
                st.experimental_rerun()
        with col2:
            if st.button("Next: Skills"):
                st.session_state.step = "Skills"
                st.experimental_rerun()

    elif st.session_state.step == "Skills":
        st.header("Skills")
        st.write("List your key skills, separated by commas.")

        # Use a text area for skills, joining the list for display and splitting for storage
        skills_str = st.text_area(
            "Skills",
            value=", ".join(st.session_state.user_data.get('skills', [])),
            help="Enter skills separated by commas (e.g., Python, React, AWS)"
        )
        st.session_state.user_data['skills'] = [s.strip() for s in skills_str.split(',') if s.strip()]

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Back"):
                st.session_state.step = "Education"
                st.experimental_rerun()
        with col2:
            if st.button("Next: Finalize"):
                st.session_state.step = "Finalize & Download"
                st.experimental_rerun()

    elif st.session_state.step == "Finalize & Download":
        st.header("Finalize & Download")
        st.write("Select your desired template, then generate and download your resume.")

        templates = ["Default", "Classic", "Modern"]

        # Display previews in columns
        cols = st.columns(len(templates))
        for i, template_name in enumerate(templates):
            with cols[i]:
                st.markdown(f"**{template_name}**")
                preview_markdown = preview_generator.generate_preview_markdown(
                    st.session_state.user_data, template_name
                )
                st.markdown(preview_markdown, unsafe_allow_html=True)

        st.markdown("---")

        # Template selection radio buttons
        st.session_state.user_data['template'] = st.radio(
            "**Select your template:**",
            templates,
            index=templates.index(st.session_state.user_data.get('template', 'Default')),
            horizontal=True
        )

        st.markdown("---")

        # Generate and Download logic
        if st.button("Generate Resume"):
            with st.spinner("Generating resume..."):
                resume_content = resume_generator.create_resume(st.session_state.user_data)
                pdf_bytes = pdf_generator.create_pdf(resume_content, template=st.session_state.user_data['template'])
                st.session_state.downloadable_pdf = pdf_bytes
            st.success("Your resume is ready for download!")

        if 'downloadable_pdf' in st.session_state:
            st.download_button(
                label="Download PDF",
                data=st.session_state.downloadable_pdf,
                file_name="resume.pdf",
                mime="application/pdf"
            )

        st.markdown("---")
        if st.button("Back"):
            if 'downloadable_pdf' in st.session_state:
                del st.session_state.downloadable_pdf
            st.session_state.step = "Skills"
            st.experimental_rerun()

if __name__ == "__main__":
    main()