import json
from openai import OpenAI

_client = OpenAI()

def analyze_ticket(ticket_text: str) -> dict:
    response = _client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": "Extract automation requirements from Jira tickets. Return only valid JSON."},
            {"role": "user", "content": f"Extract automation requirements from this Jira ticket.\n\nReturn STRICT JSON with keys: goal, actions, constraints, safety_checks.\n\nTicket:\n{ticket_text}"},
        ],
    )
    content = response.choices[0].message.content
    return json.loads(content)
