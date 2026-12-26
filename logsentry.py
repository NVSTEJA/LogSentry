import re

parsed_logs = []
malformed_lines = 0

pattern = r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) username=(?P<username>\w+) ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) status=(?P<status>SUCCESS|FAILED)"

with open("sample_auth.log", "r") as file:

    for line in file:

        line = line.strip()

        match = re.fullmatch(pattern, line)

        if match:
            log_data = match.groupdict()
            parsed_logs.append(log_data)

        else:
            malformed_lines += 1

success = sum(1 for log in parsed_logs if log["status"] == "SUCCESS")
failed = sum(1 for log in parsed_logs if log["status"] == "FAILED")

total_lines = len(parsed_logs) + malformed_lines

print("\n===== *LOGSENTRY REPORT* =======\n")

print("Total lines:", total_lines)
print("Valid logs:", len(parsed_logs))
print("Successful logins:", success)
print("Failed logins:", failed)
print("Malformed lines:", malformed_lines)
