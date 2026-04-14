![GitHub stars](https://img.shields.io/github/stars/22AD040/careergen-ai-resume-interview-assistant?style=social)
![GitHub forks](https://img.shields.io/github/forks/22AD040/careergen-ai-resume-interview-assistant?style=social)
![GitHub repo size](https://img.shields.io/github/repo-size/22AD040/careergen-ai-resume-interview-assistant)

---

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Gemini](https://img.shields.io/badge/Gemini-2.5-brightgreen)
![LangChain](https://img.shields.io/badge/LangChain-AI-green)
![LangSmith](https://img.shields.io/badge/LangSmith-Tracing-orange)
![AI](https://img.shields.io/badge/Generative-AI-purple)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 💼 CareerGen AI – Resume + Interview Assistant

> 🚀 AI-powered system to **generate ATS-optimized resumes, mock interview questions, and improve answers** using **Gemini 2.5 + Streamlit**

---

## 🌟 Overview

**CareerGen AI** is a real-world GenAI application that helps users:

* 📄 Generate professional resumes
* 🎯 Prepare for interviews
* ✍️ Improve answers with AI feedback
* 📊 Analyze ATS score

Designed for **students, job seekers, and GenAI enthusiasts**

---

## ✨ Features

### 📄 Resume Generator
* ATS-optimized resume
* Structured sections (Skills, Experience, Projects)
* Strong action-based bullet points
* PDF download support

---

### 📊 ATS Score Analyzer
* Keyword-based scoring
* Instant match percentage
* Resume quality feedback

---

### 🎤 Mock Interview Generator
* Generates **12 real-world interview questions**
* Based on resume content
* Covers:
  * HR
  * Technical
  * Projects
  * Problem-solving

---

### ✨ Answer Improver
* Improve answers professionally
* Makes responses:
  * Clear
  * Technical
  * Impactful
* Works **question-by-question**

---

## 📸 Screenshots

### 🧾 Resume Input
![Basic Info](assets/basic-info-form.png)
![Projects](assets/projects-experience-section.png)

---

### 📄 Generated Resume
![Resume](assets/resume-generated-success.png)
![ATS Score](assets/ats-score-download-resume.png)

---

### 🎤 Mock Interview
![Upload](assets/mock-interview-upload.png)
![Questions](assets/interview-questions.png)

---

### ✨ Answer Improver
![Improved](assets/improved-answers.png)

---

## 🧠 Tech Stack

| Technology | Purpose |
|----------|--------|
| Python | Backend |
| Streamlit | UI |
| Gemini 2.5 | LLM |
| FPDF | PDF generation |
| dotenv | Environment variables |

### 🔍 GenAI Ecosystem (Exposure)

- LangChain (prompt structuring & experimentation)  
- LangSmith (LLM tracing & debugging awareness)  

---

## 📁 Project Structure

```bash
careergen-ai/
│
├── app.py
├── chains/
│   ├── resume_chain.py
│   ├── interview_chain.py
│   ├── answer_improver.py
│
├── utils/
│   ├── parser.py
│   ├── prompts.py
│
├── assets/
├── outputs/
├── .env
├── .gitignore
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/22AD040/careergen-ai-resume-interview-assistant.git
cd careergen-ai-resume-interview-assistant
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create `.env` file:

```env
# 🔑 Gemini API
GEMINI_API_KEY=your_api_key_here

# 📊 LangSmith (optional)
LANGCHAIN_API_KEY=your_langsmith_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=CareerGen-AI
```

---

## ▶️ Run App

```bash
streamlit run app.py
```

---

## 🚀 Use Cases

* 🎓 Students preparing for placements
* 💼 Job seekers
* 🤖 GenAI project showcase
* 🧠 Interview practice tool

---

## 🔒 Security

* ✅ API keys stored in `.env`
* ❌ No hardcoded secrets
* 🔐 `.env` ignored via `.gitignore`

---

## 🚀 Future Improvements

* 📂 PDF resume parsing
* 🧠 RAG-based suggestions
* 🎙 Voice-based interview
* 🌐 Deployment (Streamlit Cloud)

---

## 👩‍💻 Author

**Ratchita B**  
🚀 GenAI Engineer | AI Developer  

---

## ⭐ Support

If you like this project:

👉 Star ⭐ the repo  
👉 Share with others  

---

## 📜 License

MIT License