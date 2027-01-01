<p align="center"><img src="assets/banner.svg" alt="Slack Reminders Automation with Python, Pandas & Google Colab" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Google Colab"> <img src="https://img.shields.io/badge/Slack-4A154B?style=for-the-badge" alt="Slack"> <img src="https://img.shields.io/badge/2024-13807A?style=for-the-badge" alt="2024"> <img src="https://img.shields.io/badge/Demo%20data-6E7781?style=for-the-badge" alt="Demo data"></p>

# Slack Reminders Automation with Python, Pandas & Google Colab

**Python (Pandas) | Google Colab | Slack | 2024 | Built at iSchool (EdTech)**

A script that reads the session schedule and sends the daily summary, instructor reminders and team announcements to Slack automatically.

> [!NOTE]
> This is a demo rebuilt with **made-up data**. It shows how the real system was designed and built; no client or employer data is included.

### Real project vs this demo

- **Real project (iSchool):** automatic reminders and announcements for 500+ instructors and 500K+ learners across 3K+ daily sessions; sending them dropped from about 5 minutes to about 1 minute or less.
- **This demo:** 15 made-up sessions and 2 announcements.


### Project details

| | |
|---|---|
| **Role** | Built the scripts myself at iSchool as an Operations Specialist |
| **Company** | iSchool, an EdTech company teaching coding to children: 500+ instructors, 500K+ learners and 3K+ daily sessions |
| **Timeline** | About a month of work, closed in August 2024 (the date is when the last task was done) |
| **What it covers** | Session schedules, instructor reminders and team announcements sent to Slack automatically from Python (Pandas) in Google Colab |
| **Results** | Sending time dropped from about 5 minutes to about 1 minute or less, with far fewer repetitive manual messages |

## Contents

[Problem](#the-problem-it-solved) · [Before and after](#before-and-after) · [How it works](#how-it-works) · [Preview](#preview) · [How I built it](#how-i-built-it) · [Try it](#try-the-sample)

## The problem it solved

- The operations team typed the same reminders, schedules and announcements by hand every day.
- It took time, and messages were easy to forget or send late.

## Before and after

| Before | After |
|---|---|
| Reminders and schedules typed by hand every day. | Daily summary and reminders go out automatically. |
| Messages forgotten or sent late. | A dry run shows every message before it is sent. |

## How it works

```mermaid
flowchart LR
    A[Session schedule<br/>Google Sheets] --> B[CSV export]
    B --> C[Python + Pandas<br/>in Google Colab]
    C --> D[Daily summary]
    C --> E[Instructor reminders]
    C --> F[Scheduled announcements]
    D --> G[Slack]
    E --> G
    F --> G
```

| Tab / File | What it holds |
|---|---|
| src/slack_reminders.py | The script: load the schedule, build the messages, post to Slack |
| slack_reminders_colab.ipynb | The same steps as a Google Colab notebook |
| sample/sessions.csv | Made-up session schedule |
| sample/announcements.csv | Made-up announcements with send dates |

## Preview

**Dry run output of the script on the sample schedule**

<img src="assets/terminal.svg" alt="Dry run output of the script on the sample schedule" width="100%">

## How I built it

| Step | What I did | Tools |
|:---:|---|---|
| **1** | Exported the session schedule from Google Sheets as a CSV file | Google Sheets |
| **2** | Loaded and sorted the schedule by start time | Python, Pandas |
| **3** | Built a daily summary of today's sessions and how many are still pending | Pandas filtering |
| **4** | Picked the sessions starting in the next few hours and wrote a reminder for each instructor | Pandas, Python date handling |
| **5** | Added scheduled announcements that go to the right channel on the right day | Pandas |
| **6** | Sent every message to Slack through an Incoming Webhook | Slack webhook, Python |
| **7** | Ran it from Google Colab so the team needs nothing installed | Google Colab |

## Outcome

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

`Python` · `Pandas` · `Google Colab` · `Slack Incoming Webhooks` · `Google Sheets`

## Try the sample

Run the script on the files in [`sample/`](sample) or open the notebook in Google Colab.

## Skill this project added

Moving from spreadsheets to code: Python and Pandas for data, and a script that talks to Slack.

---

<p align="center"><b>Elhousain Salah Moustafa</b> · Operations &amp; Data Analytics · <a href="https://www.linkedin.com/in/elhousain-salah-moustafa">LinkedIn</a> · <a href="https://github.com/elhousainsalah">All projects</a></p>
