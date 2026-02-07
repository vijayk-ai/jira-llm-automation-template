import os
import requests

def fetch_jira_ticket(issue_key: str) -> str:
    """
    Fetch a Jira issue via REST API. Requires env: JIRA_URL, JIRA_API_MAIL, JIRA_API_KEY.
    JIRA_URL must be the base (e.g. https://your-domain.atlassian.net), not the board/backlog path.
    """
    base_url = os.environ.get("JIRA_URL", "").rstrip("/")
    if "/jira/software" in base_url or "/boards" in base_url or "/backlog" in base_url:
        base_url = base_url.split("/jira/")[0] if "/jira/" in base_url else base_url.split("/boards")[0].split("/backlog")[0]
    email = os.environ.get("JIRA_API_MAIL")
    api_key = os.environ.get("JIRA_API_KEY")
    if not all([base_url, email, api_key]):
        return f"[No Jira config] Use JIRA_URL, JIRA_API_MAIL, JIRA_API_KEY. Example ticket for {issue_key}: As a user I want the system to run a daily backup script and log the result."
    url = f"{base_url}/rest/api/3/issue/{issue_key}"
    auth = (email, api_key)
    try:
        r = requests.get(url, auth=auth, headers={"Accept": "application/json"})
        r.raise_for_status()
        data = r.json()
        fields = data.get("fields", {})
        summary = fields.get("summary", "")
        desc = (fields.get("description") or {}).get("content", [])
        desc_text = ""
        for block in desc:
            if block.get("type") == "paragraph" and block.get("content"):
                for c in block["content"]:
                    if c.get("type") == "text":
                        desc_text += c.get("text", "")
        return f"Key: {issue_key}\nSummary: {summary}\nDescription: {desc_text or '(none)'}"
    except requests.RequestException as e:
        return f"[Jira error for {issue_key}] {e}\nUse this as example ticket: As a user I want the system to run a daily backup and log the result."
