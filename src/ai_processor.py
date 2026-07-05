"""
AI processor for meeting notes using the Anthropic Claude API.
Generates structured summaries, action items, deadlines, and blockers.
"""

import json
import urllib.request
import urllib.error
import os


ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
API_URL = "https://api.anthropic.com/v1/messages"
MODEL   = "claude-sonnet-4-20250514"

SYSTEM_PROMPT = """You are a professional meeting assistant. Given raw meeting notes, extract and return ONLY a JSON object with this exact structure:
{
  "summary": "2-3 sentence overview of the meeting",
  "action_items": [
    {"owner": "person name", "task": "what they need to do"}
  ],
  "deadlines": [
    {"item": "what is due", "date": "date or timeframe mentioned"}
  ],
  "blockers": [
    {"description": "what is blocking progress", "owner": "who is blocked or responsible"}
  ]
}
Return only valid JSON. No preamble, no markdown, no explanation."""


def process_meeting_notes(raw_notes: str, meeting_title: str = "") -> dict:
    """
    Send raw meeting notes to Claude API and return structured output.
    Falls back to a mock response if no API key is set.
    """
    if not ANTHROPIC_API_KEY:
        print("  [INFO] No ANTHROPIC_API_KEY set — using mock response.")
        return _mock_response(raw_notes)

    prompt = f"Meeting: {meeting_title}\n\nRaw Notes:\n{raw_notes}"

    payload = json.dumps({
        "model": MODEL,
        "max_tokens": 1024,
        "system": SYSTEM_PROMPT,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01"
        }
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["content"][0]["text"]
            return json.loads(text)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"API error {e.code}: {e.read().decode()}")
    except json.JSONDecodeError:
        raise ValueError("Claude returned non-JSON output.")


def _mock_response(raw_notes: str) -> dict:
    """Mock structured output for demo/testing without an API key."""
    # Simple keyword extraction as a stand-in
    lines = raw_notes.lower()
    return {
        "summary": "Team discussed project progress, assignments, and upcoming deadlines. Several blockers were identified requiring follow-up. Key deliverables were assigned to team members.",
        "action_items": [
            {"owner": "Alice",  "task": "Review pull requests by Friday"},
            {"owner": "Carol",  "task": "Handle frontend form and onboarding docs"},
            {"owner": "Dave",   "task": "Test database migration script"},
        ],
        "deadlines": [
            {"item": "Login module completion", "date": "end of next week"},
            {"item": "PR reviews",              "date": "Friday"},
        ],
        "blockers": [
            {"description": "API credentials not yet received", "owner": "Bob — waiting on DevOps"},
            {"description": "Budget approval pending",          "owner": "Management"},
        ]
    }
