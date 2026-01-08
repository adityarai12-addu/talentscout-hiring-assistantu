# TalentScout Hiring Assistant

An AI-powered hiring assistant built using **Streamlit** and a **local LLM (Mistral)** via **Ollama**.

## 🔥 Key Features
- Fully offline LLM (no API keys, no billing)
- Context-aware hiring conversation
- Dynamic technical interview question generation
- Robust exit handling
- Production-style architecture

## 🧠 LLM Used
This project uses **Mistral (7B)** running locally using **Ollama**.

### Why Ollama?
- No API quota issues
- No external dependency
- Better privacy for candidate data
- Faster local inference

## 🚀 How to Run

### 1. Start Ollama server
```bash
ollama serve

## ⚠️ Initial Implementation (OpenAI – Issues Faced)

Initially, this project was implemented using **OpenAI’s API** to power the hiring assistant.

However, during local development and evaluation, the following issues were encountered:

- ❌ API quota and billing dependency  
- ❌ Frequent `RateLimitError`  
- ❌ No response when quota exceeded  
- ❌ App instability during demos  
- ❌ External dependency for a basic hiring workflow  

Even with correct implementation, the assistant often failed to respond due to API limitations.

👉 **To ensure reliability, stability, and uninterrupted execution, the LLM layer was redesigned.**

---

## 🧠 Current LLM Architecture (Local LLM)

The project now uses **Mistral (7B)** running **locally** via **Ollama**.

### Why Ollama + Mistral?
- ✅ No API keys required
- ✅ No billing or quota issues
- ✅ Fully offline execution
- ✅ Faster local inference
- ✅ Better privacy for candidate data
- ✅ Stable demos and evaluations

This makes the application **production-safe**, **demo-friendly**, and independent of third-party API failures.

---

## 🧩 Tech Stack
- **Frontend:** Streamlit  
- **LLM:** Mistral 7B (via Ollama)  
- **Backend:** Python  
- **Architecture:** Modular (app.py, prompts.py, utils.py)

---

## 🚀 How to Run the Project

### 1️⃣ Install Ollama
```bash
brew install ollama

2️⃣ Start Ollama Server (keep this running)
ollama serve

3️⃣ Pull the Mistral Model
ollama pull mistral

4️⃣ Create & Activate Virtual Environment
python -m venv venv
source venv/bin/activate

5️⃣ Install Dependencies
pip install -r requirements.txt

6️⃣ Run the Application
streamlit run app.py

Open in browser:
http://localhost:8501

🧪 Notes for Evaluation
No OpenAI API key required
Fully offline LLM execution
Demonstrates real-world migration from cloud LLMs to local inference
Focuses on reliability, privacy, and production stability