# app/analyzers/statement_analyzer.py

def analyze_statement(statement: str):
    """
    A simple analyzer that breaks down a statement into:
    - Intent (what it’s trying to do)
    - Keywords
    - Type (question, command, or statement)
    """

    result = {}

    lower_stmt = statement.lower()

    # Determine type
    if "?" in statement:
        result["type"] = "question"
    elif any(word in lower_stmt for word in ["generate", "create", "make", "build"]):
        result["type"] = "command"
    else:
        result["type"] = "statement"

    # Extract keywords
    keywords = [word for word in lower_stmt.split() if word.isalpha() and len(word) > 3]
    result["keywords"] = keywords[:10]  # limit to first 10

    # Infer intent
    if "data" in lower_stmt or "test" in lower_stmt:
        result["intent"] = "Generate or analyze test data"
    elif "analyze" in lower_stmt:
        result["intent"] = "Analyze given text or statement"
    else:
        result["intent"] = "General understanding"

    return result
