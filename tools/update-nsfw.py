#!/usr/bin/env python3
"""Regenerate lists/nsfw.txt from hagezi/dns-blocklists (GPLv3).

Converts the upstream NSFW list to this repository's hosts format. Hosts
entries match exact names only, so "www." is added for each main domain, and
hostnames from tools/nsfw-extra.txt are merged in.

Usage:
  python3 tools/update-nsfw.py    then run ./build.sh
"""
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/wildcard/nsfw-onlydomains.txt"
MIN_DOMAINS = 100_000  # refuse a truncated or broken download
ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "lists" / "nsfw.txt"
EXTRA = ROOT / "tools" / "nsfw-extra.txt"
HOSTNAME = re.compile(r"(?=.{4,253}$)([a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?\.)+[a-z][a-z0-9-]*[a-z0-9]")
# Second-level suffixes such as co.uk, where the main domain has three labels.
SECOND_LEVEL = {"ac", "co", "com", "edu", "gob", "gov", "ne", "net", "nom", "or", "org"}


def parse(text):
    lines = (line.strip().lower() for line in text.splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def is_main_domain(domain):
    labels = domain.split(".")
    return len(labels) == 2 or (
        len(labels) == 3 and len(labels[2]) == 2 and labels[1] in SECOND_LEVEL
    )


def main():
    with urllib.request.urlopen(SOURCE, timeout=60) as response:
        upstream = parse(response.read().decode("utf-8"))
    domains = {d for d in upstream if HOSTNAME.fullmatch(d)}
    if len(domains) < MIN_DOMAINS:
        sys.exit(f"Only {len(domains)} domains downloaded; lists/nsfw.txt was not changed")

    hosts = domains | {f"www.{d}" for d in domains if is_main_domain(d)}
    hosts |= set(parse(EXTRA.read_text(encoding="utf-8")))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    header = f"""\
# Title: NSFW Domains
# Description: Not safe for work (NSFW) websites
# Homepage: https://github.com/Lacrimosica/social-media-domains-reference-list
# License: GNU GPLv3
# Last modified: {now}
# Format: hosts
# Entries: {len(hosts)}
# URL: https://raw.githubusercontent.com/Lacrimosica/social-media-domains-reference-list/main/lists/nsfw.txt
# Source: https://github.com/hagezi/dns-blocklists (GPLv3), converted by tools/update-nsfw.py
#
"""
    body = "".join(f"0.0.0.0 {host}\n" for host in sorted(hosts))
    OUTPUT.write_text(header + body, encoding="utf-8")
    print(f"{len(upstream)} upstream domains, {len(upstream) - len(domains)} skipped as invalid, {len(hosts)} entries written")


if __name__ == "__main__":
    main()
