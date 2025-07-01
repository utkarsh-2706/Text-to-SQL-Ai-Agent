from langchain_experimental.sql import SQLDatabaseChain
from langchain.sql_database import SQLDatabase
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

db = SQLDatabase.from_uri(
    f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)

llm = ChatGroq(
    temperature=0,
    model_name="llama-3.3-70b-versatile",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

sql_prompt = PromptTemplate.from_template("""
You are an intelligent AI agent that translates natural language to SQL for a MySQL Chinook database.
Use this format:
Question: {input}
SQLQuery: <valid SQL query>

{chat_history}
""")

# Add memory
memory = ConversationBufferMemory(
    memory_key="chat_history",
    input_key="input",
    return_messages=True
)

sql_chain = LLMChain(
    llm=llm,
    prompt=sql_prompt,
    memory=memory,
    verbose=True
)

def generate_sql_from_question(question: str) -> str:
    response = sql_chain.run(input=question)
    for line in response.split("\n"):
        if line.strip().lower().startswith("sqlquery:"):
            return line.split(":", 1)[1].strip()
    raise ValueError("SQL query not found in response:\n" + response)