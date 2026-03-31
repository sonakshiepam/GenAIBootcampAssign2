import requests

DIAL_API_KEY = "YOUR_DIAL_API_KEY"
DIAL_URL = "YOUR_DIAL_ENDPOINT"
MODEL = "YOUR_MODEL_NAME"


def call_llm(prompt):
    headers = {
        "Authorization": f"Bearer {DIAL_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(DIAL_URL, headers=headers, json=data)
    return response.json()


def call_llm(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )
    return response['choices'][0]['message']['content']


# Task 1
def classify_and_prioritize(ticket_text):
    prompt = f"""
    Classify the support ticket into one of:
    Bug, Feature Request, Question, Praise, Complaint.

    Assign priority: High, Medium, Low.

    Return STRICT JSON only:
    {{"category": "...", "priority": "..."}}

    Ticket:
    {ticket_text}
    """
    return call_llm(prompt)


# Task 2
def solve_logic_puzzle(puzzle):
    prompt = f"""
    Solve the logic puzzle.

    Puzzle:
    {puzzle}

    Return ONLY final order as comma-separated names.
    """
    return call_llm(prompt)


# Task 3
def generate_python_function(description):
    prompt = f"""
    Generate a Python function for the following description.

    Only return code. No explanation.

    Description:
    {description}
    """
    return call_llm(prompt)


# Task 4
def parse_email_body(email_text):
    prompt = f"""
    Extract Name, Email, Phone from the primary sender signature.

    Ignore forwarded content and other signatures.

    Return STRICT JSON:
    {{"name": "...", "email": "...", "phone": "..."}}

    If not found, return None.

    Email:
    {email_text}
    """
    return call_llm(prompt)
