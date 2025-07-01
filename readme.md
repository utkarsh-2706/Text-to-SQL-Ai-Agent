# 💬 SQL AI Chatbot

An AI-powered chatbot that understands natural language questions and generates **real-time SQL queries** on a **MySQL database** — powered by **LangChain**, **Groq**, **FastAPI**, and **React**.

---

## 🚀 Features

- 🔍 Ask questions in plain English about your MySQL database
- 🤖 Converts them into executable SQL queries using LLM
- 🧠 LLM-based reasoning with LangChain
- ⚡ Lightning-fast responses via Groq (Mixtral / LLaMA3)
- 💻 Modern React-based chat UI
- 🗃️ Works with real Chinook Sample Database
- 🧠 (WIP) Add memory for follow-up query understanding

---

## 📸 Demo

![Screenshot](https://your-screenshot-url-if-any.com)

---

## 🏗️ Tech Stack

| Layer       | Technology                 |
|-------------|----------------------------|
| Frontend    | React + Axios              |
| Backend     | FastAPI + LangChain        |
| Model       | Groq (Mixtral / LLaMA3)    |
| Database    | MySQL (Chinook Sample DB)  |

---

## 📂 Project Structure

SQL-AI-Chatbot/
├── backend/
│ ├── main.py
│ ├── query_agent.py
│ └── requirements.txt
├── frontend/
│ ├── src/
│ │ ├── App.jsx
│ │ ├── App.css
│ │ └── api.js
│ ├── public/
│ └── package.json
├── .gitignore
└── README.md


---

## 🛠️ Setup Instructions

### ✅ Prerequisites

- Node.js & npm
- Python 3.10+
- MySQL server
- Groq API Key → [groq.com](https://console.groq.com/)
- Chinook MySQL DB → [Download Here](https://github.com/lerocha/chinook-database)

---

### ⚙️ Backend Setup (FastAPI + LangChain + Groq)

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # (or source venv/bin/activate on macOS/Linux)

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn main:app --reload

Ensure query_agent.py is configured with:
SQLDatabase.from_uri("mysql+mysqlconnector://username:password@localhost/chinook")

Also set your Groq API key in environment variable or in the code securely.


## 💻 Frontend Setup (React)

cd frontend

# Install packages
npm install

# Run React development server
npm start
Frontend is served at: http://localhost:3000

🧠 Coming Soon
 Add memory for better contextual follow-ups

 Natural language table exploration (describe artist)

 Charts/graphs for numerical results

 Authentication & user chat history

 Docker deployment

 Hosted public demo

📦 Chinook Sample DB Info
Download MySQL .sql version here:
🔗 https://github.com/lerocha/chinook-database

Use MySQL Workbench or command line to import.

🙌 Credits
LangChain

Groq

FastAPI

Chinook DB

Built with 💚 by Utkarsh Sharma

