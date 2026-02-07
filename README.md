# Jira → LangChain automation (end-to-end)

Generate and run a Python automation script from a Jira ticket.

**Flow:** Fetch Jira issue → LLM extracts spec → LLM generates Python script → Write script → (Optional) Run script.

---

## Step-by-step: how to run the test

Do these in order in your terminal.

**Step 1.** Open a terminal and go to the project root:

```bash
cd /Users/vijayk/GenAI/LLM_Basics
```

**Step 2.** Load environment variables from `.env` (so `OPENAI_API_KEY` and Jira settings are set):

```bash
export $(grep -v '^#' .env | xargs)
```

**Step 3.** Go into the automation folder:

```bash
cd jira_langchain_automation
```

**Step 4.** Generate the automation script from the Jira ticket (fetches ticket, calls OpenAI, writes `automation/generated_script.py`):

```bash
../.venv/bin/python main.py
```

You should see: `Automation script generated.`

**Step 5.** Run the generated script:

```bash
../.venv/bin/python automation/runner.py
```

You should see: `Executing automation script...` and then the script’s output.

---

## 1. Prerequisites

- **Python 3.10+** with the LLM_Basics venv (recommended) or `pip install -r requirements.txt`
- **Environment variables** (e.g. in `LLM_Basics/.env`):
  - `OPENAI_API_KEY` – required for analyze + generate
  - `JIRA_URL` – Jira base URL, e.g. `https://your-domain.atlassian.net` (no `/jira/software/...` or `/boards/...`)
  - `JIRA_API_MAIL` – your Atlassian account email
  - `JIRA_API_KEY` – [Atlassian API token](https://id.atlassian.com/manage-profile/security/api-tokens)

---

## 2. Run end-to-end

From **`LLM_Basics`** (so `.env` is one level up and can be loaded):

```bash
cd /Users/vijayk/GenAI/LLM_Basics

# Load .env (optional; OpenAI client also reads OPENAI_API_KEY from the environment)
export $(grep -v '^#' .env | xargs)

# Go into the automation project
cd jira_langchain_automation

# Step 1: Generate script from Jira ticket (uses OPENAI_API_KEY; fetches ticket if Jira env is set)
../.venv/bin/python main.py

# Step 2: Run the generated script
../.venv/bin/python automation/runner.py
```

One-liner from `LLM_Basics` (generation + run):

```bash
cd /Users/vijayk/GenAI/LLM_Basics && export $(grep -v '^#' .env | xargs) && cd jira_langchain_automation && ../.venv/bin/python main.py && ../.venv/bin/python automation/runner.py
```

---

## 3. Change the Jira issue

Edit `main.py` and set `issue_key` to your ticket (e.g. `"SCRUM-42"`). Default is `"AUTO-1"`.

---

## 4. Optional: use `run.sh` for generation only

From inside `jira_langchain_automation`:

```bash
./run.sh
```

This only runs `main.py` (generate script). Run `../.venv/bin/python automation/runner.py` afterward to execute the script.
# jira-llm-automation-template
