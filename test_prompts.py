
from prompts import (
    SYSTEM_PROMPT,
    concept_prompt,
    practice_prompt,
    feedback_prompt
)

print("SYSTEM PROMPT")
print(SYSTEM_PROMPT)

print("\nCONCEPT PROMPT")
print(concept_prompt("Operating System", "Beginner"))

print("\nPRACTICE PROMPT")
print(practice_prompt("DBMS", "Medium", 5))

print("\nFEEDBACK PROMPT")
print(feedback_prompt(
    "What is an Operating System?",
    "It manages computer hardware and software."
))
