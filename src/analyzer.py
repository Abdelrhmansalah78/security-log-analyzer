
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


if __name__ == "__main__":
    results = analyze_logs(LOG_FILE)

    print("=== SSH Security Log Analysis ===")
    print(f"Total Failed Attempts: {sum(results.values())}")

    for ip, count in results.most_common():
        print(f"{ip}: {count} failed attempts")

