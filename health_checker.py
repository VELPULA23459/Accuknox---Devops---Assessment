import argparse
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

def check(url, timeout=5):
    request = Request(url, headers={"User-Agent": "HealthChecker/1.0"})
    try:
        with urlopen(request, timeout=timeout) as response:
            status = response.status
            return 200 <= status < 300, f"HTTP {status}"
    except HTTPError as exc:
        return False, f"HTTP {exc.code}"
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        return False, str(exc)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--checks", type=int, default=1)
    parser.add_argument("--interval", type=float, default=5)
    parser.add_argument("--timeout", type=float, default=5)
    args = parser.parse_args()
    if args.checks < 1 or args.interval < 0 or args.timeout <= 0:
        parser.error("Use positive checks/timeout and nonnegative interval")
    if not args.url.startswith(("http://", "https://")):
        parser.error("URL must begin with http:// or https://")

    passed = 0
    for i in range(args.checks):
        up, detail = check(args.url, args.timeout)
        passed += int(up)
        print(f"Check {i + 1}: {'UP' if up else 'DOWN'} ({detail})")
        if i < args.checks - 1:
            time.sleep(args.interval)
    print(f"Availability: {100 * passed / args.checks:.1f}%")
    raise SystemExit(0 if passed == args.checks else 1)
