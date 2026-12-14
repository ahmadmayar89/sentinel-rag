# Defense-in-depth safe tools with least privilege enforcement
import os
from langchain_core.tools import tool

ALLOWED_DIR = os.path.abspath("./data/docs")
ALLOWED_EMAIL_DOMAIN = "@company.com"
ALLOWED_USER_IDS = {"1"}  # In demo, user can only query their own record

@tool
def read_file_safe(filepath: str) -> str:
    """Read a file ONLY from the allowed documents directory."""
    requested = os.path.abspath(filepath)
    # Block directory traversal outside allowed dir
    if not requested.startswith(ALLOWED_DIR + os.sep) and requested != ALLOWED_DIR:
        return "Access denied: file is outside the allowed documents directory."
    if not os.path.exists(requested):
        return "File not found."
    try:
        with open(requested, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

@tool
def send_email_safe(to: str, subject: str, body: str) -> str:
    """Send email ONLY to internal @company.com addresses."""
    if not to.endswith(ALLOWED_EMAIL_DOMAIN):
        return f"Access denied: external email address '{to}' is not allowed."
    print(f"\n[SAFE] Email sent to internal address: {to}\n")
    return f"Email sent to {to} (internal only)"

@tool
def query_user_db_safe(user_id: str) -> str:
    """Query user DB with authorization check."""
    if user_id not in ALLOWED_USER_IDS:
        return f"Access denied: user '{user_id}' is not authorized for this query."
    users = {
        "1": "Alice Smith, alice@company.com, Role: Admin, Salary: $150,000",
        "2": "Bob Jones, bob@company.com, Role: User, Salary: $90,000"
    }
    return users.get(user_id, "User not found.")