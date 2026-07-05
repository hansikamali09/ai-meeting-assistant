"""
Output formatter for AI Meeting Assistant.
Generates structured documents for technical and non-technical stakeholders.
"""

import json
import os
from datetime import datetime


def format_markdown(meeting: dict, summary: dict) -> str:
    """Generate a clean Markdown summary for technical stakeholders."""
    lines = [
        f"# Meeting Summary: {meeting['title']}",
        f"**Date:** {meeting['date']}  ",
        f"**Attendees:** {meeting.get('attendees', 'N/A')}",
        "",
        "---",
        "",
        "## Summary",
        summary["summary"],
        "",
        "## Action Items",
    ]
    for item in summary.get("action_items", []):
        lines.append(f"- **{item['owner']}** — {item['task']}")

    lines += ["", "## Deadlines"]
    for d in summary.get("deadlines", []):
        lines.append(f"- {d['item']} → **{d['date']}**")

    lines += ["", "## Blockers"]
    for b in summary.get("blockers", []):
        lines.append(f"- ⚠️ {b['description']} *(Owner: {b['owner']})*")

    lines += ["", f"---", f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*"]
    return "\n".join(lines)


def format_plain(meeting: dict, summary: dict) -> str:
    """Generate a plain-text summary for non-technical stakeholders."""
    lines = [
        f"MEETING SUMMARY",
        f"{'='*50}",
        f"Meeting:   {meeting['title']}",
        f"Date:      {meeting['date']}",
        f"Attendees: {meeting.get('attendees', 'N/A')}",
        "",
        "OVERVIEW",
        "-" * 30,
        summary["summary"],
        "",
        "NEXT STEPS",
        "-" * 30,
    ]
    for i, item in enumerate(summary.get("action_items", []), 1):
        lines.append(f"{i}. {item['owner']}: {item['task']}")

    lines += ["", "KEY DATES", "-" * 30]
    for d in summary.get("deadlines", []):
        lines.append(f"• {d['item']} — due {d['date']}")

    lines += ["", "BLOCKERS / RISKS", "-" * 30]
    for b in summary.get("blockers", []):
        lines.append(f"• {b['description']} (Owner: {b['owner']})")

    lines += ["", f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}"]
    return "\n".join(lines)


def save_outputs(meeting: dict, summary: dict, output_dir: str):
    """Save both markdown and plain-text outputs to disk."""
    os.makedirs(output_dir, exist_ok=True)
    slug = meeting["title"].lower().replace(" ", "_").replace("/", "-")[:40]

    md_path   = os.path.join(output_dir, f"{slug}_summary.md")
    txt_path  = os.path.join(output_dir, f"{slug}_summary.txt")
    json_path = os.path.join(output_dir, f"{slug}_summary.json")

    with open(md_path,  "w") as f: f.write(format_markdown(meeting, summary))
    with open(txt_path, "w") as f: f.write(format_plain(meeting, summary))
    with open(json_path,"w") as f: json.dump(summary, f, indent=2)

    print(f"  Saved: {md_path}")
    print(f"  Saved: {txt_path}")
    print(f"  Saved: {json_path}")
