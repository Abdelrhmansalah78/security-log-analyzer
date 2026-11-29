
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path
from collections import Counter
import re

LOG_FILE = Path("sample_logs/ssh_sample.txt")


def analyze_logs(file_path):
    failed_attempts = Counter()

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if "Failed password" in line:
                match = re.search(
                    r"from (\d{1,3}(?:\.\d{1,3}){3}) port",
                    line
                )

                if match:
                    ip_address = match.group(1)
                    failed_attempts[ip_address] += 1

    return failed_attempts



def detect_brute_force(file_path, threshold=3, window_minutes=5):
    attempts = defaultdict(deque)
    alerts = []
    alerted_ips = set()

    window = timedelta(minutes=window_minutes)

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if "Failed password" not in line:
                continue

            match = re.search(
                r"from (\d{1,3}(?:\.\d{1,3}){3}) port",
                line
            )

            if not match:
                continue

            ip = match.group(1)

            try:
                timestamp = datetime.strptime(
                    line[:15], "%b %d %H:%M:%S"
                )
            except ValueError:
                continue

            attempts[ip].append(timestamp)

            while (
                attempts[ip]
                and timestamp - attempts[ip][0] > window
            ):
                attempts[ip].popleft()

            if len(attempts[ip]) >= threshold and ip not in alerted_ips:
                alerts.append({
                    "ip": ip,
                    "attempts": len(attempts[ip]),
                    "timestamp": timestamp
                })
                alerted_ips.add(ip)

    return alerts



if __name__ == "__main__":
    results = analyze_logs(LOG_FILE)

    print("=== SSH Security Log Analysis ===")
    print(f"Total Failed Attempts: {sum(results.values())}")

    for ip, count in results.most_common():
        print(f"{ip}: {count} failed attempts")

    alerts = detect_brute_force(LOG_FILE)

    print("\n=== Security Alerts ===")

    if not alerts:
        print("No suspicious brute-force activity detected.")
    else:
        for alert in alerts:
            print(
                f"[ALERT] Possible SSH brute-force: "
                f"{alert['ip']} - "
                f"{alert['attempts']} failed attempts"
            )

