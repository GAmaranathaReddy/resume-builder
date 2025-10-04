# AI-Powered Resume Builder

This is a web application that helps users build a professional resume with the assistance of an AI model. The application guides the user through a series of questions and then generates a structured resume draft, which can be downloaded as a non-editable PDF.

## Features

-   **Step-by-Step Guidance**: A clean, multi-page interface that guides the user through each section of the resume: Personal Info, Work Experience, Education, and Skills.
-   **Dynamic Experience Form**: Easily add, edit, and remove multiple work experience entries.
-   **Visual Template Selection**: At the final step, choose from multiple professional resume templates ("Default," "Classic," "Modern") with live visual previews.
-   **AI Integration**: Uses a Llama3.2:1B model (currently mocked) to generate resume content based on your input.
-   **PDF Export**: Allows users to download the final resume as a non-editable PDF.

## Technology Stack

-   **Frontend**: Streamlit
-   **Backend**: Python
-   **PDF Generation**: reportlab
-   **AI Model**: Llama3.2:1B (mocked)

## Project Structure
```
resume_builder/
├── app/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_integration.py
│   │   ├── preview_generator.py
│   │   ├── resume_generator.py
│   │   └── pdf_generator.py
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── __init__.py
├── requirements.txt
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd resume_builder
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\\Scripts\\activate`
```

### 3. Install dependencies

Install the required Python packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4. Configure the AI Model Endpoint (Optional)

The application uses a mocked AI model by default. To configure a real Llama3.2:1B endpoint, you need to set the following environment variables:

```bash
export LLAMA_API_URL="your-llama-api-url"
export LLAMA_API_KEY="your-llama-api-key"
```

You can also modify the `llm_integration.py` file to fit your specific API requirements.

## How to Run

To run the application locally, use the following Streamlit command from the `resume_builder` directory:

```bash
streamlit run app/main.py
```

The application will be available in your web browser, usually at `http://localhost:8501`.

## How to Use

1.  **Navigate to the app URL**.
2.  **Personal Info**: Fill in your name, contact details, and a professional summary.
3.  **Experience**: Add one or more professional roles using the dynamic form.
4.  **Education**: Enter your educational background.
5.  **Skills**: List your key skills, separated by commas.
6.  **Finalize & Download**: In the final step, view the visual previews, select your desired resume template, and click "Generate Resume" followed by "Download PDF".