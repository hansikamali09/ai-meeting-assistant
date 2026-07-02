-- AI Workflow Meeting Assistant
-- Stores raw meeting notes and structured AI-generated outputs

CREATE TABLE IF NOT EXISTS meetings (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    date        TEXT NOT NULL,
    attendees   TEXT,
    raw_notes   TEXT NOT NULL,
    created_at  TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS meeting_summaries (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    meeting_id      INTEGER NOT NULL,
    summary         TEXT,
    action_items    TEXT,  -- JSON array
    deadlines       TEXT,  -- JSON array
    blockers        TEXT,  -- JSON array
    generated_at    TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (meeting_id) REFERENCES meetings(id)
);

-- Seed: sample raw meeting notes
INSERT INTO meetings (title, date, attendees, raw_notes) VALUES (
    'Sprint Planning - Q1',
    '2025-01-13',
    'Alice, Bob, Carol, Dave',
    'We need to finish the login module by end of next week. Bob is blocked on the API credentials, waiting on DevOps. Carol will handle the frontend form. Alice to review PRs by Friday. Dave mentioned the database migration script is ready but needs testing. Also discussed the onboarding docs - nobody has started them yet. Carol said she can do it after the login work. Budget approval for new tools is still pending from management. Next meeting in two weeks.'
);

INSERT INTO meetings (title, date, attendees, raw_notes) VALUES (
    'Stakeholder Update - Product',
    '2025-01-15',
    'Alice, Manager, Client Rep',
    'Client wants the dashboard by January 30th. Manager approved the extra dev resources. Alice will lead the dashboard work. Still waiting on final design mockups from the design team - expected Thursday. We need to document all the API endpoints before the demo. Alice mentioned the current test coverage is low and we should fix that before going live. The client asked for a mobile-friendly version too. Timeline is tight.'
);
