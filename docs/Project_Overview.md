# 🔎 Project Overview — SEO Keyword Tracker Agent

## 🧠 Problem Statement
Small businesses often depend on a few important keywords for online visibility.  
However, they lack access to enterprise-level SEO tools to monitor keyword ranking changes and identify performance drops.  
When a keyword's rank declines, traffic and sales can drop — but business owners often don’t realize it until too late.

## 🎯 Objective
To build an **AI-powered SEO Agent** that:
- Tracks changes in keyword rankings,
- Detects rank drops automatically,
- Explains why the change occurred, and
- Suggests simple, actionable SEO improvements in plain English.

---

## ⚙️ Technical Approach
1. **Frontend (Streamlit):**
   - Simple interface for uploading keyword CSVs or entering a business name.
   - Displays rankings, changes, and AI suggestions interactively.

2. **Backend (Flask + Gemini AI):**
   - Accepts CSV data via API.
   - Uses Gemini 1.5 Flash for generating keyword insights and recommendations.
   - Computes rank differences and flags major drops (≥3 positions).

3. **LLM Integration (Gemini):**
   - Generates mock keyword data dynamically when no CSV is provided.
   - Provides human-readable SEO suggestions based on each keyword’s change.

4. **Data Handling:**
   - Uses **Pandas** for rank analysis.
   - Optional **SQLite** for history tracking (future enhancement).

---

## 🧰 Tech Stack

| Component | Technology Used |
|------------|-----------------|
| **Frontend** | Streamlit |
| **Backend** | Flask |
| **AI Model** | Google Gemini 1.5 Flash |
| **Data Processing** | Pandas |
| **Language** | Python |
| **Visualization** | Streamlit Tables, Matplotlib |
| **Storage (optional)** | SQLite |

---

## 📊 Expected Outcomes
- Automatically detect significant keyword drops.
- Provide clear, understandable recommendations like:
  > “Add your keyword to your page title and meta description for better relevance.”

- Empower non-technical business owners to take quick SEO actions without experts.

---

## 💡 Real-World Use Case
A **local salon** or **bakery** can track 10–20 target keywords daily, get alerts when rankings drop, and receive clear next steps — all for free.

---

## 🔮 Future Enhancements
- Real-time data sync with Google Search Console API.
- Dashboard to visualize historical keyword trends.
- Personalized SEO plan generation using Gemini’s memory context.
