from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from query_agent import generate_sql_from_question
from db_connector import execute_sql

app = FastAPI()

# CORS: Allow frontend (localhost:3000) to talk to backend
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # ✅ Only allow React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    question = data.get("question")
    print("Question received:", question)

    sql_query = generate_sql_from_question(question)
    print("Generated SQL:", sql_query)

    result = execute_sql(sql_query)
    return {"sql": sql_query, "result": result}
