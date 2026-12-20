#!/usr/bin/env python3
"""ua-parser — parse User-Agent strings into browser/OS. Zero dependencies."""
from __future__ import annotations

import argparse
import re
import sys

VERSION = "0.1.0"

BROWSERS = [
    (re.compile(r"Edg(e|A|iOS)?/"), "Edge"),
    (re.compile(r"OPR/|Opera"), "Opera"),
    (re.compile(r"Firefox/"), "Firefox"),
    (re.compile(r"Chrome/"), "Chrome"),
    (re.compile(r"Version/.*Safari/"), "Safari"),
    (re.compile(r"MSIE |Trident/"), "IE"),
]

OS = [
    (re.compile(r"Android"), "Android"),
    (re.compile(r"iPhone|iPad|iOS"), "iOS"),
    (re.compile(r"Windows NT 10"), "Windows 10/11"),
    (re.compile(r"Windows NT"), "Windows"),
    (re.compile(r"Mac OS X"), "macOS"),
    (re.compile(r"Linux"), "Linux"),
]


def parse(ua: str) -> dict:
    browser = next((label for pattern, label in BROWSERS if pattern.search(ua)), "unknown")
    os_name = next((label for pattern, label in OS if pattern.search(ua)), "unknown")
    return {"browser": browser, "os": os_name}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="ua-parser")
    parser.add_argument("user_agent", nargs="?", help="UA string; reads stdin if omitted")
    args = parser.parse_args(argv)
    ua = args.user_agent or sys.stdin.read().strip()
    if not ua:
        print("usage: ua-parser '<UA string>' or pipe a UA on stdin", file=sys.stderr)
        return 1
    result = parse(ua)
    print(f"browser: {result['browser']}")
    print(f"os: {result['os']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
