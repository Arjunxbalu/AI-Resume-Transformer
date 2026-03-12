# AI Resume Transformer

An AI-powered web application that rewrites and optimizes resumes according to a target job description.
This tool helps users transform their existing resume to better match job requirements using **Google Gemini AI** and an easy-to-use **Streamlit interface**.

---

## Project Overview

The **AI Resume Transformer** allows users to:

* Upload an existing resume in **PDF format**
* Paste a **target job description**
* Automatically generate a **tailored resume** optimized for the job role

The application uses **Google Gemini Generative AI** to analyze the resume and rewrite it with improved structure, keywords, and professional language suitable for **ATS (Applicant Tracking Systems)**.

---

## Features

* Upload resume in **PDF format**
* Extract text from resume automatically
* Paste a **target job description**
* AI-powered resume rewriting
* Generates a **clean, ATS-friendly resume**
* Download the rewritten resume
* Simple **Streamlit web interface**

---

## Technologies Used

* **Python**
* **Streamlit** – Web application interface
* **Google Gemini API** – AI resume generation
* **PyPDF2** – PDF text extraction
* **Markdown** – Output formatting

---

## Project Structure

```
AI-Resume-Transformer
│
├── app.py            # Main Streamlit application
├── README.md         # Project documentation
├── requirements.txt  # Python dependencies
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Transformer.git
cd AI-Resume-Transformer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

If you do not have a requirements file, install manually:

```bash
pip install streamlit google-generativeai PyPDF2
```

---

## Setup Gemini API

1. Get an API key from **Google AI Studio**
2. Replace the API key in the code:

```python
genai.configure(api_key="YOUR_API_KEY")
```

⚠️ **Important:** Never expose your API key in public repositories.

---

## Running the Application

Run the Streamlit app using:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## How It Works

1. Upload your **old resume (PDF)**.
2. Paste the **target job description**.
3. Click **Generate New Resume**.
4. The AI analyzes the resume and job description.
5. A **rewritten ATS-optimized resume** is generated.
6. Download the updated resume.

---

## Example Workflow

```
Upload Resume → Add Job Description → Generate → Download Optimized Resume
```

---

## Future Improvements

* Export resume as **PDF or DOCX**
* Add **resume score analysis**
* Highlight missing skills
* Add **multiple resume templates**
* Support **LinkedIn profile import**

---

## License

This project is for **educational purposes**.

---

## Author

**Arjun Krishna B S**

---

If you want, I can also help you make a **better GitHub repo like a professional AI project** by adding:

* `requirements.txt`
* `.gitignore`
* **better folder structure**
* **cool GitHub badges**
* **project screenshots**

Just tell me 👍
