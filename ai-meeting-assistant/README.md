# AI Workflow Meeting Assistant

A Python-based tool using the Claude AI API to process raw meeting notes and generate structured summaries, action items, deadlines, and blockers — formatted for both technical and non-technical stakeholders.

## Tech Stack
- **Python 3** — Core logic, API integration, OOP structure
- **Claude API (Anthropic)** — AI-powered structured output generation
- **SQLite + SQL** — Meeting storage and summary persistence
- **JSON** — Structured output format

## Features
- Processes raw meeting notes → structured JSON via Claude API
- Extracts: summary, action items (with owners), deadlines, blockers
- Generates Markdown output (technical stakeholders) and plain-text (non-technical)
- Stores all meetings and summaries in SQLite database
- Works without API key using mock responses (for demo/testing)
- Full unit test suite

## Project Structure
```
main.py           - Entry point
src/
  ai_processor.py - Claude API integration + mock fallback
  database.py     - SQLite storage layer
  formatter.py    - Markdown + plain-text output generation
sql/
  schema.sql      - Database schema + seed meetings
outputs/          - Auto-generated summary files
tests/
  test_assistant.py - Unit tests
```

## Setup
```bash
pip3 install anthropic   # optional — works without it too
export ANTHROPIC_API_KEY="your-key-here"   # optional for real AI output
```

## Run
```bash
# Process all seeded meetings (uses mock if no API key)
python3 main.py

# Process custom notes
python3 main.py --title "Team Sync" --attendees "Alice, Bob" --notes "Alice will finish the report by Thursday. Bob is blocked on access."
```

## Run Tests
```bash
python3 -m pytest tests/ -v
# or
python3 tests/test_assistant.py
```

## Sample Output
```
MEETING SUMMARY
==================================================
Meeting:   Sprint Planning
Date:      2025-01-13

OVERVIEW
Alice is blocked on API credentials. Carol owns the frontend form...

NEXT STEPS
1. Alice: Review PRs by Friday
2. Bob: Resolve API credentials with DevOps

KEY DATES
• Login module — due end of next week

BLOCKERS / RISKS
• API credentials missing (Owner: Bob)
```
