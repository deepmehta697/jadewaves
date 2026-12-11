"""Mint private recipient links and report the site's Meet Deep GA4 events."""
from __future__ import annotations

import argparse
from datetime import date, datetime
from html import escape
import os
from pathlib import Path
import secrets
import sqlite3
from urllib.parse import parse_qs, urlsplit

from config import load_config

PUBLIC_URL = "https://jadewavesenterprise.com/meet-deep/"
FIRST_DAY = "2026-12-11"
DATA = Path.home() / "Library" / "Application Support" / "Jade Waves" / "Meet Deep"
EVENTS = {
    "meet_deep_link_visit": "Link visits",
    "meet_deep_video_start": "Started",
    "meet_deep_video_halfway": "Halfway",
    "meet_deep_video_finish": "Finished",
}


def private_store():
    DATA.mkdir(parents=True, mode=0o700, exist_ok=True)
    connection = sqlite3.connect(DATA / "recipients.sqlite3")
    connection.execute(
        "CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, recipient TEXT NOT NULL, "
        "created TEXT NOT NULL)"
    )
    return connection


def create_link(recipient):
    recipient = recipient.strip()
    if not recipient:
        raise ValueError("Enter a recipient or company label.")
    code = secrets.token_hex(16)
    with private_store() as store:
        store.execute("INSERT INTO links VALUES (?, ?, ?)", (code, recipient, date.today().isoformat()))
    print(f"{PUBLIC_URL}#ref={code}")


def analytics_reports(start):
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account

    config, _ = load_config()
    credentials = service_account.Credentials.from_service_account_file(
        config["google_service_account_key_path"],
        scopes=["https://www.googleapis.com/auth/analytics.readonly"],
    )
    endpoint = (
        "https://analyticsdata.googleapis.com/v1beta/properties/"
        + config["ga4_property_id"] + ":runReport"
    )
    request = {
        "dateRanges": [{"startDate": start, "endDate": "today"}],
        "metrics": [{"name": "eventCount"}, {"name": "totalUsers"}],
        "dimensionFilter": {"filter": {"fieldName": "eventName", "inListFilter": {"values": list(EVENTS)}}},
        "limit": 10000,
    }
    with AuthorizedSession(credentials) as session:
        def query(dimensions):
            offset = 0
            results = []
            thresholded = False
            while True:
                response = session.post(endpoint, json={
                    **request, "dimensions": [{"name": name} for name in dimensions],
                    "offset": offset,
                }, timeout=20)
                if not response.ok:
                    raise RuntimeError(f"Analytics report request returned HTTP {response.status_code}.")
                data = response.json()
                rows = data.get("rows", [])
                results.extend(rows)
                thresholded |= data.get("metadata", {}).get("subjectToThresholding", False)
                offset += len(rows)
                if not rows or offset >= data.get("rowCount", 0):
                    return results, thresholded

        totals, totals_thresholded = query(["eventName"])
        locations, locations_thresholded = query(["eventName", "pageLocation"])
    return totals, locations, totals_thresholded or locations_thresholded


def report(start):
    total_rows, location_rows, thresholded = analytics_reports(start)
    totals = {row["dimensionValues"][0]["value"]: [int(x["value"]) for x in row["metricValues"]]
              for row in total_rows}
    per_code = {}
    for row in location_rows:
        event, location = [x["value"] for x in row["dimensionValues"]]
        code = parse_qs(urlsplit(location).query).get("meet_ref", [""])[0]
        if code:
            per_code.setdefault(code, {})[event] = int(row["metricValues"][0]["value"])

    with private_store() as store:
        links = store.execute("SELECT code, recipient, created FROM links ORDER BY created DESC, rowid DESC").fetchall()
    overall = "".join(
        f"<tr><th>{label}</th><td>{totals.get(event, [0, 0])[0]:,}</td>"
        f"<td>{totals.get(event, [0, 0])[1]:,}</td></tr>" for event, label in EVENTS.items()
    )
    recipients = ""
    for code, recipient, created in links:
        events = per_code.get(code, {})
        cells = "".join(f"<td>{events.get(event, 0):,}</td>" for event in EVENTS)
        href = escape(PUBLIC_URL + "#ref=" + code)
        recipients += f'<tr><th>{escape(recipient)}</th><td>{created}</td>{cells}<td><a href="{href}">Email link</a></td></tr>'
    if not recipients:
        recipients = '<tr><td colspan="7">No individual links have been created yet.</td></tr>'
    path = DATA / "tracking-report.html"
    freshness = f"Events from {start}. Refreshed {datetime.now().astimezone():%d %b %Y, %H:%M %Z}."
    privacy_note = (" Analytics indicated that some rows may be hidden by privacy thresholds."
                    if thresholded else "")
    path.write_text(f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Meet Deep tracking report</title>
<style>
body{{background:#f3f0e8;color:#1f2523;font:16px/1.55 system-ui,sans-serif;margin:48px auto;padding:0 24px;max-width:960px}}
h1,h2{{font-family:Georgia,serif;font-weight:400}} h1{{font-size:clamp(30px,5vw,48px);margin:.3em 0}}
.company,a{{color:#0e5a50}} .company{{font-size:.82rem;letter-spacing:.12em;font-weight:600}}
.table{{overflow:auto}} table{{border-collapse:collapse;width:100%;background:#fbfaf6}}
th,td{{border-bottom:1px solid #cccfc5;padding:10px 13px;text-align:left;white-space:nowrap}}
thead{{background:#0e5a50;color:#fbfaf6}}
</style>
<main><div class="company">JADE WAVES ENTERPRISE · PRIVATE REPORT</div><h1>Meet Deep tracking</h1>
<p>{escape(freshness)} Analytics can take time to process new events.{privacy_note}</p>
<h2>All tracked visits</h2><div class="table"><table>
<thead><tr><th>Action</th><th>Events</th><th>Distinct Analytics users</th></tr></thead>
<tbody>{overall}</tbody></table></div>
<h2>Individual email links</h2><div class="table"><table>
<thead><tr><th>Recipient label</th><th>Created</th><th>Link visits</th><th>Started</th>
<th>Halfway</th><th>Finished</th><th>Link</th></tr></thead><tbody>{recipients}</tbody></table></div>
<p>Individual rows show event counts attributed to each link. A forwarded link keeps its original
label, and a link visit may come from an email security scan. The report cannot confirm identity.
Halfway means at least 50% played. Finished means the end was reached and at least 95% played.
Analytics settings, blocked scripts and unavailable consent may reduce counts.</p>
</main></html>''', encoding="utf-8")
    print(path)


def main():
    # Recipient names and the annotated report are stored only on this computer.
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    link = commands.add_parser("link", help="Create a new link and save its private label")
    link.add_argument("recipient")
    analytics = commands.add_parser("report", help="Refresh the local analytics report")
    analytics.add_argument("--since", type=date.fromisoformat, default=date.fromisoformat(FIRST_DAY))
    args = parser.parse_args()
    try:
        if args.command == "link":
            create_link(args.recipient)
        else:
            report(args.since.isoformat())
    except (KeyError, OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f"Meet Deep tracking: {exc}\n")


if __name__ == "__main__":
    main()
