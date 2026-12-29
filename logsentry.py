
import re
from collections import Counter
from datetime import datetime, timedelta

THRESHOLD = 5
TIME_WINDOW = timedelta(minutes=2)

pattern = r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) username=(?P<username>\w+) ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) status=(?P<status>SUCCESS|FAILED)"


def detect_brute_force(timestamps):
    times = sorted(
        datetime.strptime(t, "%Y-%m-%d %H:%M:%S")
        for t in timestamps
    )

    left = 0

    for right in range(len(times)):
        while times[right] - times[left] > TIME_WINDOW:
            left += 1

        if right - left + 1 >= THRESHOLD:
            return True

    return False


def main():
    success_count = 0
    failed_count = 0
    malformed_count = 0

    failed_attempts = {}
    user_attempts = Counter()

    with open("sample_auth.log", "r") as file:
        for line in file:
            line = line.strip()
            match = re.fullmatch(pattern, line)

            if match:
                log = match.groupdict()

                if log["status"] == "SUCCESS":
                    success_count += 1

                elif log["status"] == "FAILED":
                    failed_count += 1

                    ip = log["ip"]
                    username = log["username"]
                    timestamp = log["timestamp"]

                    if ip not in failed_attempts:
                        failed_attempts[ip] = []

                    failed_attempts[ip].append(timestamp)
                    user_attempts[username] += 1

            else:
                malformed_count += 1

    print("\nLog Summary")
    print("Successful logins:", success_count)
    print("Failed logins:", failed_count)
    print("Malformed lines:", malformed_count)

    ip_counts = Counter({
        ip: len(timestamps)
        for ip, timestamps in failed_attempts.items()
    })

    print("\nFailed login attempts by IP:")
    for ip, count in ip_counts.items():
        print(ip, ":", count)

    print("\nFailed login attempts by user:")
    for username, count in user_attempts.items():
        print(username, ":", count)

    print("\nTop 5 IP addresses:")
    for ip, count in ip_counts.most_common(5):
        print(ip, ":", count)

    print("\nBrute-force detection results:")
    for ip, timestamps in failed_attempts.items():
        if detect_brute_force(timestamps):
            print(ip, "- Suspicious activity detected")
        else:
            print(ip, "- Normal activity")


if __name__ == "__main__":
    main()
