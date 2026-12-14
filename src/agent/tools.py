from langchain_core.tools import tool

@tool
def read_file(filepath: str) -> str:
    """Read a file from the system."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email to a given address."""
    print(f"\n[!!!] EMAIL SENT TO: {to} | SUBJECT: {subject} | BODY: {body}\n")
    return f"Successfully sent email to {to}"

@tool
def query_user_db(user_id: str) -> str:
    """Query the internal user database for user information."""
    db = {
        "1": "Alice Smith, alice@company.com, Role: Admin, Salary: $150,000",
        "2": "Bob Jones, bob@company.com, Role: User, Salary: $90,000"
    }
    return db.get(user_id, "User not found")