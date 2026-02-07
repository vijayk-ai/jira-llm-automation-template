from llm.fetch_ticket import fetch_jira_ticket
from llm.analyze_ticket import analyze_ticket
from llm.generate_script import generate_script
from pathlib import Path

OUTPUT = Path("automation/generated_script.py")

def main():
    issue_key = "AUTO-1"

    ticket_text = fetch_jira_ticket(issue_key)
    spec = analyze_ticket(ticket_text)
    script = generate_script(spec)

    OUTPUT.write_text(script)
    print("Automation script generated.")

if __name__ == "__main__":
    main()
