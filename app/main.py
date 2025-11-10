# app/main.py

from fastapi import FastAPI
from app.generators.faker_generator import generate_faker_data
from app.analyzers.statement_analyzer import analyze_statement

app = FastAPI(title="GenAI Test Data System")

@app.get("/")
def home():
    return {"message": "Welcome to the GenAI Test Data Generator & Analyzer"}

@app.post("/generate_test_data")
def generate_test_data(prompt: str):
    """
    Generate test data based on the prompt using Faker.
    Example: "Generate a fake user with name, email and address"
    """
    data = generate_faker_data(prompt)
    return {"prompt": prompt, "generated_data": data}

@app.post("/analyze_statement")
def analyze_statement_api(statement: str):
    """
    Analyze a statement and return a structured explanation.
    """
    result = analyze_statement(statement)
    return {"input": statement, "analysis": result}
