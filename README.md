# Slack Reminders Automation with Python, Pandas & Google Colab

**Python (Pandas) | Google Colab | Slack | 2024 | Built at iSchool (EdTech)**

A script that reads the session schedule and sends the daily summary, instructor reminders and team announcements to Slack automatically.

> **Note:** This is a demo rebuilt with made-up data. It shows how the real system was designed and built; no client or employer data is included.

## The problem it solved

- The operations team typed the same reminders, schedules and announcements by hand every day.
- It took time, and messages were easy to forget or send late.

## What's inside

| Tab / File | What it holds |
|---|---|
| src/slack_reminders.py | The script: load the schedule, build the messages, post to Slack |
| slack_reminders_colab.ipynb | The same steps as a Google Colab notebook |
| sample/sessions.csv | Made-up session schedule |
| sample/announcements.csv | Made-up announcements with send dates |

## How I built it

| Step | What I did | Tools |
|---|---|---|
| 1 | Exported the session schedule from Google Sheets as a CSV file | Google Sheets |
| 2 | Loaded and sorted the schedule by start time | Python, Pandas |
| 3 | Built a daily summary of today's sessions and how many are still pending | Pandas filtering |
| 4 | Picked the sessions starting in the next few hours and wrote a reminder for each instructor | Pandas, Python date handling |
| 5 | Added scheduled announcements that go to the right channel on the right day | Pandas |
| 6 | Sent every message to Slack through an Incoming Webhook | Slack webhook, Python |
| 7 | Ran it from Google Colab so the team needs nothing installed | Google Colab |

## Result

- Reminders, schedules and announcements go out on time without anyone typing them.
- A dry-run mode prints the messages first, so they can be checked before sending.

## How to run

```bash
pip install -r requirements.txt
# Dry run: prints the messages only
python src/slack_reminders.py --now "2026-01-12 16:00"
# Post for real through a Slack Incoming Webhook
export SLACK_WEBHOOK_URL="<your webhook url>"
python src/slack_reminders.py --send
```

## Tools used

Python, Pandas, Google Colab, Slack Incoming Webhooks, Google Sheets

## Try the sample

Run the script on the files in [`sample/`](sample) or open the notebook in Google Colab.

## Skill this project added

Moving from spreadsheets to code: Python and Pandas for data, and a script that talks to Slack.
