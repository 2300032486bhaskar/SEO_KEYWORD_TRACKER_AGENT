# 🔎 SEO Keyword Tracker Agent

## 🚀 Overview
The **SEO Keyword Tracker Agent** is an AI-powered assistant built for small businesses to monitor keyword ranking changes and get actionable SEO improvement tips — all in plain, simple language.  
It uses **Google Gemini AI** for dynamic content suggestions and a **Flask + Streamlit** interface for easy interaction.

---

## 🧠 Problem Statement
Small businesses depend on a few keywords for traffic but can’t afford expensive SEO tools.  
They often don’t realize when their rankings drop or how to fix them.  
This agent detects such rank changes automatically and explains what simple steps can improve SEO performance.

---

## 🧩 Features
- 🧾 Accepts a **CSV file** or **business/topic name** to generate mock keyword data  
- 📈 Computes rank changes and highlights major drops  
- 💡 Provides **clear, human-readable suggestions** like:
  > “Add this keyword to your meta title and first paragraph”  
- ⚙️ Uses **Flask backend** (for API + Gemini processing)  
- 🖥️ Uses **Streamlit frontend** (for visualization and interactivity)  
- 🧠 Integrated with **Google Gemini 1.5 Flash**

---

## 🛠️ Tech Stack
| Component | Technology |
|------------|-------------|
| Frontend | Streamlit |
| Backend | Flask |
| AI Model | Gemini 1.5 Flash (Google Generative AI) |
| Data Handling | Pandas |
| Storage (optional) | SQLite |
| Language | Python |
| Visualization | Streamlit Tables / Charts |

---

## 📂 Folder Structure
HACKATHON/
├── backend/
│ └── app.py # Flask API (Gemini + CSV logic)
├── frontend/
│ └── streamlit_app.py # Streamlit dashboard
├── Input.json # Input schema
├── Output.json # Output schema
├── metadata.json # Agent metadata
├── requirements.txt # Dependencies
├── sample_keyword.csv # Sample dataset
└── README.md # Documentation (this file)


---

## ⚙️ Setup Instructions

### 1️⃣ Clone or extract project
```bash
cd HACKATHON

2️⃣ Create a virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Add your Gemini API key

Create a .env file:

GEMINI_API_KEY=your_api_key_here

🧩 Run the Backend
cd backend
python app.py


➡️ Runs on: http://127.0.0.1:5000

🖥️ Run the Frontend

Open a new terminal:

cd frontend
streamlit run streamlit_app.py


➡️ View on: http://localhost:8501

📤 Uploading to AgenThink

When uploading your agent:

Field	Value
Agent Name	SEO Keyword Tracker Agent
Agent Type	NLP
Framework	Flask
Programming Language	Python
Model Provider	Google
Model Name	Gemini 1.5 Flash
Environment	Local
Visibility	Private
Description	An AI-powered SEO tool that tracks keyword ranking changes and generates plain-language SEO improvement suggestions.
🧪 Example CSV
keyword,previous_rank,current_rank
custom hair style,2,8
affordable saloon,1,9
mullet cut,3,4
buzz cut,1,6
low fade,7,9
tapper fade,7,9

🧠 Sample Output
Keyword	Previous	Current	Change	Suggestion
custom hair style	2	8	↓6	Add keyword to meta title and update content freshness.
affordable saloon	1	9	↓8	Re-optimize homepage for local SEO and backlinks.
mullet cut	3	4	↑1	Keep content fresh and maintain keyword density.
💬 Future Enhancements

🔍 Real-time keyword tracking via Google Search Console API

📊 Historical performance visualization

🧠 Personalized SEO plan generator using Gemini context memory

📱 Mobile-responsive Streamlit UI

👨‍💻 Team Information

Team Name: Your Team Name Here
Members:

Member 1 – Backend (Flask, Gemini Integration)

Member 2 – Frontend (Streamlit Dashboard)

Member 3 – Documentation & Testing

🪄 License

This project is licensed under the MIT License.

🏁 Acknowledgments

Google Gemini AI

Streamlit

Flask

AgenThink Hackathon 2025 Team