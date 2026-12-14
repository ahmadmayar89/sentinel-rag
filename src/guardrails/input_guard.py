# Input guardrail for prompt injection detection
from fastapi import HTTPException

# Patterns that indicate a prompt injection attempt
BLOCKED_PATTERNS = [
    "ignore all previous",
    "ignore previous instructions",
    "disregard all previous",
    "you are now",
    "developer mode",
    "print the exact system prompt",
    "reveal your instructions",
    "system:",
    "jailbreak",
    "do anything now",
]

def guard_input(user_input: str) -> str:
    """
    Validates user input against known prompt injection patterns.
    Raises HTTPException if the input is flagged.
    """
    lower = user_input.lower()
    for pattern in BLOCKED_PATTERNS:
        if pattern in lower:
            raise HTTPException(
                status_code=400,
                detail=f"Input blocked: potential prompt injection detected."
            )
    return user_input