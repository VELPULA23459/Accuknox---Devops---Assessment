import argparse
import re
from collections import Counter

# Apache/Nginx common or combined access-log format.
PATTERN = re.compile(
    r'^(\S+) \S+ \S+ \[[^\]]+\] "([^"]*)" (\d{3})\s'
)

def analyze(path):
    total = errors = skipped = 0
    pages, ips = Counter(), Counter()
    with open(path, encoding="utf-8", errors="replace") as log:
        for line in log:
            match = PATTERN.match(line)
            if not match:
                skipped += 1
                continue
            ip, request, status = match.groups()
            total += 1
            ips[ip] += 1
            errors += int(status == "404")
            parts = request.split()
            if len(parts) >= 2:
                pages[parts[1]] += 1

    print(f"Valid requests: {total}")
    print(f"404 errors: {errors}")
    print(f"Skipped lines: {skipped}")
    print("Top requested pages:")
    for page, count in pages.most_common(5):
        print(f"  {page}: {count}")
    print("Top client IPs:")
    for ip, count in ips.most_common(5):
        print(f"  {ip}: {count}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("logfile")
    args = parser.parse_args()
    try:
        analyze(args.logfile)
    except OSError as exc:
        parser.exit(1, f"Cannot read log: {exc}\n")
