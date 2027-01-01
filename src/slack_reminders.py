"""
Slack reminders and announcements from a session schedule.

Reads the session schedule and the announcements list (CSV or a Google Sheet
exported as CSV), builds the messages with Pandas and posts them to Slack
through an Incoming Webhook.

Runs in dry-run mode by default: it only prints the messages.
Set SLACK_WEBHOOK_URL and pass --send to post them for real.
"""
import argparse
import json
import os
import urllib.request
from datetime import datetime, timedelta

import pandas as pd


def load_sessions(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["start_time"])
    return df.sort_values("start_time")


def upcoming_sessions(df: pd.DataFrame, now: datetime, hours_ahead: int) -> pd.DataFrame:
    window_end = now + timedelta(hours=hours_ahead)
    return df[(df["start_time"] >= now) & (df["start_time"] <= window_end)]


def reminder_text(row: pd.Series) -> str:
    return (f"{row['slack_handle']} reminder: {row['course']} with {row['group']} "
            f"starts at {row['start_time']:%H:%M} on {row['start_time']:%a %d %b}. "
            f"Please join 10 minutes early.")


def daily_summary(df: pd.DataFrame, day: datetime) -> str:
    today = df[df["start_time"].dt.date == day.date()]
    if today.empty:
        return f"No sessions scheduled for {day:%a %d %b}."
    pending = (today["status"] == "Pending").sum()
    lines = [f"*Sessions for {day:%a %d %b}: {len(today)}* ({pending} still pending confirmation)"]
    for _, r in today.iterrows():
        lines.append(f"- {r['start_time']:%H:%M} | {r['course']} | {r['group']} | {r['instructor']} | {r['status']}")
    return "\n".join(lines)


def due_announcements(path: str, now: datetime) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["send_at"])
    return df[df["send_at"].dt.date == now.date()]


def post_to_slack(webhook_url: str, text: str, channel: str | None = None) -> None:
    payload = {"text": text}
    if channel:
        payload["channel"] = channel
    req = urllib.request.Request(webhook_url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        resp.read()


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--sessions", default="sample/sessions.csv")
    p.add_argument("--announcements", default="sample/announcements.csv")
    p.add_argument("--now", help="Simulated current time, e.g. 2026-01-12 14:00")
    p.add_argument("--hours-ahead", type=int, default=3)
    p.add_argument("--send", action="store_true", help="Post to Slack instead of printing")
    args = p.parse_args()

    now = datetime.strptime(args.now, "%Y-%m-%d %H:%M") if args.now else datetime.now()
    sessions = load_sessions(args.sessions)

    messages = [(None, daily_summary(sessions, now))]
    messages += [(None, reminder_text(r)) for _, r in upcoming_sessions(sessions, now, args.hours_ahead).iterrows()]
    messages += [(r["channel"], r["message"]) for _, r in due_announcements(args.announcements, now).iterrows()]

    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    for channel, text in messages:
        if args.send and webhook:
            post_to_slack(webhook, text, channel)
        else:
            print(f"[{channel or 'default channel'}]\n{text}\n")


if __name__ == "__main__":
    main()
