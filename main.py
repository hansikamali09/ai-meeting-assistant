"""
AI Workflow Meeting Assistant — Main Runner
Processes raw meeting notes → structured summaries via Claude API → saves outputs.

Usage:
    python3 main.py                      # Process all seeded meetings from DB
    python3 main.py --notes "your notes" --title "Meeting Title"  # Process custom input
"""

import sys
import os
import argparse

sys.path.insert(0, os.path.dirname(__file__))
from src.database    import init_db, get_all_meetings, save_meeting, save_summary, get_summary
from src.ai_processor import process_meeting_notes
from src.formatter   import save_outputs, format_plain

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def process_all_meetings():
    meetings = get_all_meetings()
    if not meetings:
        print("No meetings found in database.")
        return

    print(f"\nProcessing {len(meetings)} meeting(s)...\n")
    for meeting in meetings:
        print(f"📋 {meeting['title']} ({meeting['date']})")
        existing = get_summary(meeting["id"])
        if existing:
            print("  [SKIP] Summary already exists.")
            print(format_plain(meeting, existing))
            continue

        structured = process_meeting_notes(meeting["raw_notes"], meeting["title"])
        save_summary(meeting["id"], structured)
        save_outputs(meeting, structured, OUTPUT_DIR)
        print(format_plain(meeting, structured))
        print()


def process_custom(title: str, notes: str, attendees: str = ""):
    print(f"\n📋 Processing: {title}\n")
    from datetime import datetime
    date = datetime.now().strftime("%Y-%m-%d")
    meeting_id = save_meeting(title, date, attendees, notes)
    meeting = {"id": meeting_id, "title": title, "date": date, "attendees": attendees}

    structured = process_meeting_notes(notes, title)
    save_summary(meeting_id, structured)
    save_outputs(meeting, structured, OUTPUT_DIR)
    print(format_plain(meeting, structured))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Workflow Meeting Assistant")
    parser.add_argument("--notes",     type=str, help="Raw meeting notes to process")
    parser.add_argument("--title",     type=str, default="Ad-hoc Meeting", help="Meeting title")
    parser.add_argument("--attendees", type=str, default="", help="Comma-separated attendees")
    args = parser.parse_args()

    init_db()

    if args.notes:
        process_custom(args.title, args.notes, args.attendees)
    else:
        process_all_meetings()
