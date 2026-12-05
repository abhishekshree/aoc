#!/usr/bin/env python3
"""Download one Advent of Code 2026 puzzle statement and input.

Usage: python3 download.py <day>

Only fixed adventofcode.com URLs are fetched; the day argument is validated
as an integer, so this script cannot be used to reach anything else.
Statement is public; input needs the AOC_SESSION environment variable.
"""

import os
import sys
import urllib.error
import urllib.request

YEAR = 2026
BASE = f"https://adventofcode.com/{YEAR}/day"
ROOT = os.path.dirname(os.path.abspath(__file__))


def load_env():
    """Read KEY=VALUE lines from .env next to this script; real env vars win."""
    try:
        with open(os.path.join(ROOT, ".env"), encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
    except FileNotFoundError:
        pass


def fetch(url, cookie=None):
    headers = {"User-Agent": "aoc-download/1.0 (personal input downloader)"}
    if cookie:
        headers["Cookie"] = f"session={cookie}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} for {url}")
    except urllib.error.URLError as e:
        sys.exit(f"network error for {url}: {e.reason}")


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: python3 download.py <day>")
    day = int(sys.argv[1])
    if not 1 <= day <= 25:
        sys.exit("day must be 1-25")

    out = os.path.join(ROOT, str(YEAR), f"day{day:02d}")
    os.makedirs(out, exist_ok=True)

    load_env()
    cookie = os.environ.get("AOC_SESSION")

    statement = fetch(f"{BASE}/{day}", cookie)
    with open(os.path.join(out, "statement.html"), "w", encoding="utf-8") as f:
        f.write(statement)
    print(f"statement -> {out}/statement.html")

    if not cookie:
        print("AOC_SESSION not set: skipped input")
        return
    data = fetch(f"{BASE}/{day}/input", cookie)
    with open(os.path.join(out, "input.txt"), "w", encoding="utf-8") as f:
        f.write(data)
    print(f"input     -> {out}/input.txt")


if __name__ == "__main__":
    main()
