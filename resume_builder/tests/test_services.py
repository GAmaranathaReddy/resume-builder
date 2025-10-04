import unittest
import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))

from services import llm_integration, resume_generator, pdf_generator, preview_generator

class TestServices(unittest.TestCase):

    def setUp(self):
        """Set up a more detailed user_data object reflecting the new UI."""
        self.user_data = {
            "personal_info": {
                "name": "Jane Doe",
                "email": "jane.doe@email.com",
                "phone": "555-123-4567",
                "linkedin": "linkedin.com/in/janedoe",
                "summary": "Experienced project manager with a knack for agile methodologies."
            },
            "work_experience": [
                {
                    "title": "Senior Project Manager",
                    "company": "Innovate Inc.",
                    "duration": "2018 - Present",
                    "description": "- Led cross-functional teams to deliver projects on time.\n- Managed project budgets and resources effectively."
                }
            ],
            "education": [
                {
                    "degree": "M.B.A.",
                    "institution": "Business School University",
                    "year": "2017"
                }
            ],
            "skills": ["Agile", "Scrum", "JIRA", "Project Management"],
            "template": "Modern"
        }
        self.resume_content = """
# Test User
## Software Engineer

### Summary
This is a test summary.

### Skills
- Python
- Testing
"""

    def test_llm_integration(self):
        """
        Test that the mock LLM integration handles the new data structure.
        """
        content = llm_integration.generate_resume_content(self.user_data)
        self.assertIsInstance(content, str)
        self.assertIn(self.user_data['personal_info']['name'], content)
        self.assertIn(self.user_data['work_experience'][0]['title'], content)
        self.assertIn(self.user_data['education'][0]['degree'], content)

    def test_resume_generator(self):
        """
        Test that the resume generator returns content from the LLM service.
        """
        content = resume_generator.create_resume(self.user_data)
        self.assertIsInstance(content, str)
        self.assertIn(self.user_data['personal_info']['name'], content)

    def test_pdf_generator_default(self):
        """
        Test that the PDF generator returns a non-empty bytes object for the default template.
        """
        pdf_bytes = pdf_generator.create_pdf(self.resume_content)
        self.assertIsInstance(pdf_bytes, bytes)
        self.assertTrue(len(pdf_bytes) > 0)
        self.assertTrue(pdf_bytes.startswith(b'%PDF-'))

    def test_pdf_templates(self):
        """
        Test that different templates produce different PDF outputs.
        """
        # Generate PDFs for each template
        pdf_default = pdf_generator.create_pdf(self.resume_content, template="Default")
        pdf_classic = pdf_generator.create_pdf(self.resume_content, template="Classic")
        pdf_modern = pdf_generator.create_pdf(self.resume_content, template="Modern")

        # Check that all are valid PDFs
        self.assertTrue(pdf_default.startswith(b'%PDF-'))
        self.assertTrue(pdf_classic.startswith(b'%PDF-'))
        self.assertTrue(pdf_modern.startswith(b'%PDF-'))

        # Assert that the outputs are not the same
        self.assertNotEqual(pdf_default, pdf_classic, "Default and Classic templates should not be identical.")
        self.assertNotEqual(pdf_default, pdf_modern, "Default and Modern templates should not be identical.")
        self.assertNotEqual(pdf_classic, pdf_modern, "Classic and Modern templates should not be identical.")

    def test_preview_generator(self):
        """
        Test that the preview generator returns valid markdown for each template.
        """
        templates = ["Default", "Classic", "Modern"]
        for template in templates:
            with self.subTest(template=template):
                markdown = preview_generator.generate_preview_markdown(self.user_data, template)
                self.assertIsInstance(markdown, str)
                self.assertTrue(len(markdown) > 0)
                # Check that the actual user data is present in the output
                self.assertIn(self.user_data['personal_info']['name'], markdown)


if __name__ == '__main__':
    unittest.main()