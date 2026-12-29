# LogSentry – Authentication Log Parser & Brute-Force Detector

## About the Project

LogSentry is a Python-based authentication log analysis tool that reads and analyzes login activity from authentication log files.

It extracts timestamps, usernames, IP addresses, and login statuses using Regular Expressions.

The project analyzes login patterns, counts failed attempts, and detects suspicious brute-force activity based on a configurable time window.

## Features

- Reads authentication log files.
- Extracts information using Regular Expressions (Regex).
- Stores parsed records using Python dictionaries and lists.
- Counts successful and failed login attempts.
- Tracks failed login attempts by IP address and username.
- Displays the top 5 IP addresses with failed login attempts.
- Detects repeated failed logins within a configurable time window.
- Identifies suspicious brute-force activity.
- Detects and skips malformed log entries.
- Includes automated tests using pytest.

## Technologies Used

- Python
- Regular Expressions (Regex)
- File Handling
- Lists and Dictionaries
- Collections Counter
- Datetime Module
- Pytest

## Brute-Force Detection Rule

LogSentry flags an IP address when it records 5 or more failed login attempts within a 2-minute time window.

The threshold and time window can be configured at the top of `logsentry.py`.

## Project Structure

```text
LogSentry/
│
├── sample_auth.log
├── logsentry.py
├── test_logsentry.py
└── README.md
```

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python logsentry.py
```

## Run Automated Tests

Execute the following command to run the pytest test cases:

```bash
python -m pytest -v
```

## Test Results

All 3 automated tests passed successfully.

- Five failed attempts within two minutes – PASSED
- Five failed attempts spread over one hour – PASSED
- Only four failed attempts – PASSED

## Ethical and Legal Notice

This project uses generated sample authentication logs for educational purposes only.

Only analyze log files from systems you own or have explicit permission to access.

Unauthorized access, scanning, or attacks against systems are illegal.

## Learning Outcomes

- Python file handling
- Regular Expressions
- Data extraction and parsing
- Lists and dictionaries
- Counting with Counter
- Date and time processing
- Sliding-window detection
- Basic brute-force detection
- Automated testing using pytest
- Error handling
