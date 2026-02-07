from openai import OpenAI

_client = OpenAI()

def _extract_python(content: str) -> str:
    """Strip markdown code fences so we get only executable Python."""
    if "```python" in content:
        start = content.index("```python") + len("```python")
        end = content.index("```", start)
        return content[start:end].strip()
    if "```" in content:
        start = content.index("```") + 3
        end = content.index("```", start)
        return content[start:end].strip()
    return content.strip()

def generate_script(spec: dict) -> str:
    import json
    spec_str = json.dumps(spec, indent=2)
    response = _client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": "You are a senior Python automation engineer. Output ONLY raw Python code: no markdown, no ``` fences, no explanation. One single block of executable Python. Use only Python standard library (no pip packages like schedule, requests, etc.) unless the spec explicitly requires one. Requirements: Safe, Idempotent, Well commented, No destructive defaults."},
            {"role": "user", "content": f"Spec:\n{spec_str}"},
        ],
    )
    return _extract_python(response.choices[0].message.content)
