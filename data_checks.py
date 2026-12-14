"""Nightly data checks for zone records.

Three checks, all read-only. They never rewrite a zone file.

1. Rate change: a stored rateChange that cannot be recomputed from the
   record (currentRate or previousRate missing), or that disagrees with the
   computed percent by more than half a point. A stored figure with a
   missing rate is how a percent built on a removed value survives.
2. Term dates: termEnd has passed but the status still describes a live
   term, or status is pain_coming after termStart has passed. termEnd
   "YYYY-MM" counts as the last day of that month; termStart "YYYY-MM" as
   the first.
3. Dated wording: a takeaway or hook that talks about the future ("going
   up in June", "starts June 2026") when that month is over, or uses
   "right now" / "just expired" style wording on a record last verified
   more than STALE_DAYS ago.

Run: python3 data_checks.py [--today YYYY-MM-DD] [--out report.md]
Exit 1 when any issue is found, 0 otherwise.
"""

from __future__ import annotations

import argparse
import calendar
import glob
import json
import os
import re
import sys
from datetime import date, timedelta

import rate_change

ROOT = os.path.dirname(os.path.abspath(__file__))
REGIONS_DIR = os.path.join(ROOT, "data", "regions")

STALE_DAYS = 45
EXEMPT_AGGREGATION = {"municipal_utility", "electric_cooperative"}
# Statuses that say a term is still running or about to start.
LIVE_TERM_STATUSES = {"stable", "pain_hit", "pain_coming", "pricing_updated", "transition"}

MONTHS = {name.lower(): i for i, name in enumerate(calendar.month_name) if name}
MONTHS.update({name.lower(): i for i, name in enumerate(calendar.month_abbr) if name})
MONTHS["sept"] = 9

_MONTH_RE = r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
_FUTURE_VERB = (
    r"\b(?:will|is going|are going|going (?:up|over|to)|goes (?:up|over|to)|jumps?|"
    r"moves?|moving|takes effect|kicks in|before it hits|is renewing|locking in|"
    r"(starts?|starting|begins?|beginning))\b"
)
# A future-tense verb followed (within the same clause) by a month, with an
# optional day and year.
FUTURE_MONTH = re.compile(
    _FUTURE_VERB + r"(?:[^.;!?]|\.(?=\d)){0,60}?\b" + _MONTH_RE + r"\b\.?(?:\s+\d{1,2}\b,?)?(?:\s+(\d{4})\b)?",
    re.IGNORECASE,
)
RELATIVE_NOW = re.compile(
    r"\b(right now|just (?:expired|rolled|ended|renewed)|imminent|about to|"
    r"this cycle|renewal window opens|before it hits|in renewal limbo)\b",
    re.IGNORECASE,
)


# ── Date helpers ──────────────────────────────────────────────────────────────

def parse_term(value, end: bool = False) -> date | None:
    """YYYY-MM-DD, or YYYY-MM as the first (or, with end, last) day of month."""
    if not value or not isinstance(value, str):
        return None
    text = value.strip()
    match = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", text)
    if not match:
        return None
    year, month = int(match.group(1)), int(match.group(2))
    if not 1 <= month <= 12:
        return None
    if match.group(3):
        try:
            return date(year, month, int(match.group(3)))
        except ValueError:
            return None
    day = calendar.monthrange(year, month)[1] if end else 1
    return date(year, month, day)


def _month_end(year: int, month: int) -> date:
    return date(year, month, calendar.monthrange(year, month)[1])


# ── Check 1: rate change ──────────────────────────────────────────────────────

def rate_change_issues(zone: dict) -> list[str]:
    info = rate_change.describe(zone)
    stored = info["stored"]
    if stored is None:
        return []
    current = rate_change.as_float(zone.get("currentRate"))
    previous = rate_change.as_float(zone.get("previousRate"))
    if current is None or previous is None:
        missing = " and ".join(
            name for name, value in (("currentRate", current), ("previousRate", previous))
            if value is None
        )
        return [
            f"stored rateChange {stored:g}% cannot be recomputed: {missing} missing. "
            "It may have been built on a rate that was later removed."
        ]
    gap = info["disagreement"]
    if gap is not None and gap > rate_change.DISAGREEMENT_POINTS:
        return [
            f"stored rateChange {stored:g}% disagrees with computed "
            f"{info['computed']:g}% ({current:g}¢ vs {previous:g}¢)"
        ]
    return []


# ── Check 2: term dates ───────────────────────────────────────────────────────

def term_date_issues(zone: dict, today: date) -> list[str]:
    if zone.get("aggregationStatus") in EXEMPT_AGGREGATION:
        return []
    status = zone.get("status") or ""
    issues = []
    end = parse_term(zone.get("termEnd"), end=True)
    start = parse_term(zone.get("termStart"))
    if end is not None and end < today and status in LIVE_TERM_STATUSES:
        issues.append(f"termEnd {zone.get('termEnd')} has passed but status is still {status}")
    if status == "pain_coming" and start is not None and start <= today:
        issues.append(
            f"status pain_coming but termStart {zone.get('termStart')} has passed; "
            "the increase is already in effect"
        )
    if start is not None and end is not None and end < start:
        issues.append(f"termEnd {zone.get('termEnd')} is before termStart {zone.get('termStart')}")
    return issues


def term_ends_soon(zone: dict, today: date, days: int = 30) -> bool:
    end = parse_term(zone.get("termEnd"), end=True)
    return end is not None and today <= end <= today + timedelta(days=days)


# ── Check 3: dated wording ────────────────────────────────────────────────────

def _written_on(zone: dict) -> date | None:
    return parse_term(zone.get("lastVerified"))


def wording_issues(zone: dict, today: date) -> list[str]:
    written = _written_on(zone)
    issues = []
    for field in ("takeaway", "hook"):
        text = zone.get(field) or ""
        if not text:
            continue
        for match in FUTURE_MONTH.finditer(text):
            start_verb, month_word, year_text = match.group(1), match.group(2), match.group(3)
            # "beginning June 2026" with a year names a term start; it stays
            # true after the date. Only an open "starts in June" goes stale.
            if start_verb and year_text:
                continue
            month = MONTHS.get(month_word.lower().rstrip("."))
            if month is None:
                continue
            if year_text:
                year = int(year_text)
            elif written is not None:
                # No year: the next occurrence of that month on or after the
                # day the text was written.
                year = written.year if month >= written.month else written.year + 1
            else:
                continue
            if _month_end(year, month) < today:
                phrase = " ".join(match.group(0).split())
                issues.append(f'{field} says "{phrase}" but {calendar.month_name[month]} {year} is over')
        if written is not None and (today - written).days > STALE_DAYS:
            phrases = []
            for match in RELATIVE_NOW.finditer(text):
                if match.group(0).lower() not in phrases:
                    phrases.append(match.group(0).lower())
            if phrases:
                quoted = ", ".join(f'"{phrase}"' for phrase in phrases)
                issues.append(
                    f"{field} says {quoted} but was last verified "
                    f"{zone.get('lastVerified')} ({(today - written).days} days ago)"
                )
    return issues


# ── Running all checks ───────────────────────────────────────────────────────

def load_zones(regions_dir: str = REGIONS_DIR) -> list[dict]:
    zones = []
    for path in sorted(glob.glob(os.path.join(regions_dir, "*.json"))):
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, list):
            continue
        source = os.path.splitext(os.path.basename(path))[0]
        for zone in data:
            if isinstance(zone, dict):
                zones.append({**zone, "_source_file": source})
    return zones


CHECKS = (
    ("rate_change", "Rate change cannot be trusted", lambda z, t: rate_change_issues(z)),
    ("term_dates", "Term dates have passed", term_date_issues),
    ("wording", "Dated wording", wording_issues),
)


def run_checks(zones: list[dict], today: date) -> dict[str, list[dict]]:
    results: dict[str, list[dict]] = {key: [] for key, _, _ in CHECKS}
    for zone in zones:
        for key, _, check in CHECKS:
            for message in check(zone, today):
                results[key].append({
                    "name": zone.get("name") or "",
                    "sourceFile": zone.get("_source_file") or "",
                    "message": message,
                })
    for rows in results.values():
        rows.sort(key=lambda row: (row["sourceFile"], row["name"], row["message"]))
    return results


def issue_count(results: dict[str, list[dict]]) -> int:
    return sum(len(rows) for rows in results.values())


def report(results: dict[str, list[dict]], today: date, ending_soon: list[dict] | None = None) -> str:
    lines = [f"# FORGE data checks — {today.isoformat()}", ""]
    total = issue_count(results)
    lines.append(f"{total} issue(s) found." if total else "No issues found.")
    lines.append("")
    for key, title, _ in CHECKS:
        rows = results.get(key) or []
        lines.append(f"## {title} ({len(rows)})")
        lines.append("")
        if not rows:
            lines.append("None.")
        for row in rows:
            lines.append(f"- **{row['name']}** ({row['sourceFile']}): {row['message']}")
        lines.append("")
    if ending_soon is not None:
        lines.append(f"## Terms ending in the next 30 days ({len(ending_soon)})")
        lines.append("")
        if not ending_soon:
            lines.append("None.")
        for zone in ending_soon:
            lines.append(
                f"- **{zone.get('name')}** ({zone.get('_source_file')}): termEnd {zone.get('termEnd')}, "
                f"status {zone.get('status')}"
            )
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--today", help="Date to check against (YYYY-MM-DD). Default: today.")
    parser.add_argument("--out", help="Write the markdown report here instead of stdout.")
    parser.add_argument("--regions", default=REGIONS_DIR, help="Directory of region JSON files.")
    args = parser.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else date.today()
    zones = load_zones(args.regions)
    results = run_checks(zones, today)
    ending = [
        z for z in zones
        if z.get("aggregationStatus") not in EXEMPT_AGGREGATION and term_ends_soon(z, today)
    ]
    text = report(results, today, ending)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text)
    else:
        sys.stdout.write(text)
    total = issue_count(results)
    print(f"[checks] {len(zones)} zones, {total} issue(s)", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
