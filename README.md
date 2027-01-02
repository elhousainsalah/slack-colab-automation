<p align="center"><img src="assets/banner.svg" alt="Slack Reminders Automation with Python, Pandas & Google Colab" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Google Colab"> <img src="https://img.shields.io/badge/Slack-4A154B?style=for-the-badge" alt="Slack"> <img src="https://img.shields.io/badge/2024-13807A?style=for-the-badge" alt="2024"> <img src="https://img.shields.io/badge/Demo%20data-6E7781?style=for-the-badge" alt="Demo data"></p>

# Slack Reminders Automation with Python, Pandas & Google Colab

**Python (Pandas) | Google Colab | Slack | 2024 | Built at iSchool (EdTech)**

A script that reads the session schedule and sends the daily summary, instructor reminders and team announcements to Slack automatically.

> [!NOTE]
> This is a demo rebuilt with **made-up data**. It shows how the real system was designed and built; no client or employer data is included.

> [!TIP]
> **Live dashboards:** [Sample dashboard](https://elhousainsalah.github.io/p/slack-reminders/) · [Try it yourself](https://elhousainsalah.github.io/p/slack-reminders/try.html) · [Google Sheet](https://docs.google.com/spreadsheets/d/1mjyLbvSEIEghWZIPsvXUjVihHrw2N7jfWLZzenxzJOo/edit?usp=sharing) · [Make your own copy](https://docs.google.com/spreadsheets/d/1mjyLbvSEIEghWZIPsvXUjVihHrw2N7jfWLZzenxzJOo/copy)

### Real project vs this demo

- **Real project (iSchool):** automatic reminders and announcements for 500+ instructors and 500K+ learners across 3K+ daily sessions; sending them dropped from about 5 minutes to about 1 minute or less.
- **This demo:** 50 made-up sessions over 5 days for 10 instructors, and 10 announcements.

### Project details

| | |
|---|---|
| **Role** | Built the scripts myself at iSchool as an Operations Specialist |
| **Company** | iSchool, an EdTech company teaching coding to children: 500+ instructors, 500K+ learners and 3K+ daily sessions |
| **Timeline** | About a month of work, closed in August 2024 (the date is when the last task was done) |
| **What it covers** | Session schedules, instructor reminders and team announcements sent to Slack automatically from Python (Pandas) in Google Colab |
| **Results** | Sending time dropped from about 5 minutes to about 1 minute or less, with far fewer repetitive manual messages |

## Contents

[Problem](#the-problem) · [Questions](#questions-this-project-answers) · [Answers](#how-each-question-is-answered) · [How it works](#how-it-works) · [Preview](#preview) · [How I built it](#how-i-built-it) · [How to run](#how-to-run) · [All formulas](#all-formulas) · [Try it](#try-it-yourself) · [Data](#data) · [Limits](#limits) · [What I learned](#what-i-learned)

## The problem

Reminders and announcements for 500+ instructors across 3K+ daily sessions were typed and sent by hand in Slack. Each round took about 5 minutes, messages were missed, and there was no daily view of which sessions were still waiting for confirmation.

## Questions this project answers

1. Which sessions run today, and which are still pending confirmation?
2. Which instructors need a reminder in the next few hours?
3. Which announcements are due today, and to which channel?
4. How can the messages be checked before anything is posted?

## How each question is answered

### 1. Which sessions run today, and which are still pending confirmation?

The script reads the session schedule with Pandas and posts one daily summary: every session with its time, course, group, instructor and status, and how many are still pending.

- **This demo:** Monday has 10 sessions, 3 still pending.
- **Where in the code:** `src/slack_reminders.py` · `sample/sessions.csv`

### 2. Which instructors need a reminder in the next few hours?

Sessions starting within the next 3 hours (a setting) get one reminder each, tagging the instructor's Slack handle.

- **This demo:** at 16:00 on Monday, 4 reminders go out for the sessions from 16:00 to 19:00.
- **Where in the code:** `src/slack_reminders.py`

### 3. Which announcements are due today, and to which channel?

Announcements are kept in a list with a send time and a channel, and the script posts only the ones due today.

- **This demo:** 10 announcements over 5 days, 2 a day, across 4 channels.
- **Where in the code:** `sample/announcements.csv`

### 4. How can the messages be checked before anything is posted?

The script runs in dry-run mode by default and only prints the messages. It posts to Slack only with --send and a webhook URL.

- **Real project:** sending reminders and announcements dropped from about 5 minutes to about 1 minute or less.
- **Where in the code:** `src/slack_reminders.py`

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
| sample/slack_reminders_sample.xlsx | The same logic as the Python script, built in Google Sheets formulas |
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

## How to run

```bash
pip install -r requirements.txt
# Dry run: prints the messages only
python src/slack_reminders.py --now "2026-01-12 16:00"
# Post for real through a Slack Incoming Webhook
export SLACK_WEBHOOK_URL="<your webhook url>"
python src/slack_reminders.py --send
```

## All formulas

Every formula in the sheet, in tab order. The same list is in the sheet's `5_Formulas` tab.

| # | Tab | Column | Header | Formula | What it does |
|:---:|---|:---:|---|---|---|
| 1 | 1_Sessions | H | Reminder Message | `=C2&" reminder: "&E2&" with "&D2&" starts at "&TEXT(F2,"hh:mm")&" on "&TEXT(F2,"ddd dd mmm")&". Please join 10 minutes early."` | Builds the reminder text, same as reminder_text in Python. |
| 2 | 2_Announcements | D | Send Today? | `=IF(INT(A2)=INT('3_Daily_Summary'!$B$1),"Yes","No")` | Yes when the announcement is due on the chosen day. |
| 3 | 3_Daily_Summary | B | Sessions | `=COUNTIFS('1_Sessions'!F:F,">="&A4,'1_Sessions'!F:F,"<"&A4+1)` | Counts the sessions on that day. |
| 4 | 3_Daily_Summary | C | Confirmed | `=COUNTIFS('1_Sessions'!F:F,">="&A4,'1_Sessions'!F:F,"<"&A4+1,'1_Sessions'!G:G,"Confirmed")` | Counts confirmed sessions on that day. |
| 5 | 3_Daily_Summary | D | Pending | `=COUNTIFS('1_Sessions'!F:F,">="&A4,'1_Sessions'!F:F,"<"&A4+1,'1_Sessions'!G:G,"Pending")` | Counts sessions still waiting for confirmation. |
| 6 | 3_Daily_Summary | E | Announcements | `=COUNTIFS('2_Announcements'!A:A,">="&A4,'2_Announcements'!A:A,"<"&A4+1)` | Counts the announcements due that day. |
| 7 | 3_Daily_Summary | F | Summary Message | `="Sessions for "&TEXT(A4,"ddd dd mmm")&": "&B4&" ("&D4&" still pending confirmation)"` | Builds the first line of the daily Slack summary. |
| 8 | 3_Daily_Summary | Totals row | Total | `=SUM(B4:B8)` | Week total for each column. |

## Tools used

`Python` · `Pandas` · `Google Colab` · `Slack Incoming Webhooks` · `Google Sheets`

## Try it yourself

| | Link |
|---|---|
| Sample dashboard, with filters | [Open](https://elhousainsalah.github.io/p/slack-reminders/) |
| Try it yourself: change the rules or edit the data and everything recalculates | [Open](https://elhousainsalah.github.io/p/slack-reminders/try.html) |
| The Google Sheet, view only | [Open](https://docs.google.com/spreadsheets/d/1mjyLbvSEIEghWZIPsvXUjVihHrw2N7jfWLZzenxzJOo/edit?usp=sharing) |
| Your own editable copy of the sheet | [Make a copy](https://docs.google.com/spreadsheets/d/1mjyLbvSEIEghWZIPsvXUjVihHrw2N7jfWLZzenxzJOo/copy) |
| The sample as an Excel file | [Download](https://github.com/elhousainsalah/slack-colab-automation/raw/main/sample/slack_reminders_sample.xlsx) |

## Data

All data in this project is **made up for the demo**. No client or employer data is included.

| Tab | What it holds |
|---|---|
| `sessions.csv / 1_Sessions` | 50 sessions over one week of January 2026, 10 a day |
| `announcements.csv / 2_Announcements` | 10 announcements |
| `3_Daily_Summary` | Sessions, confirmed, pending and announcements per day |
| `4_Python_Logic` | What each part of the Python script does, step by step |

## Limits

- It sends on a schedule. A session added after the last run waits for the next run.
- Posting to Slack needs a webhook URL. Without one it runs as a dry run and only prints the messages.
- Reminders go to one channel. Reminders per person would need each person's Slack ID.

## Keywords

`Slack automation` · `Python` · `Pandas` · `Google Colab` · `Slack webhook` · `reminder bot` · `operations automation` · `EdTech operations` · `workflow automation`

## What I learned

Moving from spreadsheets to code: Python and Pandas for data, and a script that talks to Slack.

---

<p align="center"><b>Elhousain Salah Moustafa</b> · Operations &amp; Data Analytics · <a href="https://www.linkedin.com/in/elhousain-salah-moustafa">LinkedIn</a> · <a href="https://github.com/elhousainsalah">All projects</a></p>
