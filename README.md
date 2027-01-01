# Slack & Google Colab Automation

**Python (Pandas) | Google Colab | Slack | 2024 | Built at iSchool (EdTech)**

> This repository is a demo rebuilt with made-up sample data. It shows the design and logic of the real project; no client or employer data is included.

## The problem
The operations team sent the same reminders, session schedules and announcements by hand every day. It took time and messages were easy to miss.

## What the automation does
- Reads the session schedule (exported from a Google Sheet as CSV) with **Pandas**.
- Posts a **daily summary** of today's sessions, with how many are still pending confirmation.
- Sends each instructor a **reminder** a few hours before their session.
- Sends **scheduled announcements** to the right channel on the right day.
- Runs from **Google Colab**, so the team can run it without installing anything.

## Files
| File | Purpose |
|---|---|
| `src/slack_reminders.py` | The script: load schedule, build messages, post to Slack |
| `slack_reminders_colab.ipynb` | The same steps as a Colab notebook |
| `sample/sessions.csv` | Made-up session schedule |
| `sample/announcements.csv` | Made-up announcements with send dates |

## How to run
```bash
pip install -r requirements.txt
# Dry run: prints the messages only
python src/slack_reminders.py --now "2026-01-12 16:00"
# Post for real through a Slack Incoming Webhook
export SLACK_WEBHOOK_URL="<your webhook url>"
python src/slack_reminders.py --send
```

Sample output:
```
*Sessions for Mon 12 Jan: 4* (3 still pending confirmation)
- 17:00 | Scratch Games | Group 01 | Instructor 01 | Pending
...
@instructor01 reminder: Scratch Games with Group 01 starts at 17:00 on Mon 12 Jan. Please join 10 minutes early.
```

## Skill this project added
Moving from spreadsheets to code: Python with Pandas for data handling, and connecting a script to Slack to replace repetitive manual messages.
