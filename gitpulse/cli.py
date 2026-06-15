"""CLI entry point for gitpulse."""
import subprocess
import sys
from collections import Counter
from datetime import datetime

def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    since = f"--since={days} days ago"
    out = subprocess.check_output(
        ["git", "log", since, "--format=%ad", "--date=format:%Y-%m-%d"],
        text=True,
    ).strip()
    if not out:
        print(f"No commits in the last {days} days.")
        return
    counts = Counter(out.splitlines())
    print(f"Commit activity (last {days} days):")
    for date, count in sorted(counts.items()):
        bar = "█" * count
        print(f"  {date}  {bar} ({count})")
