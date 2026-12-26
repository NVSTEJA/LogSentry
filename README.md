
## LogSentry – Authentication Log Parser

## About the Project

LogSentry is a beginner-friendly Python project that reads and analyzes authentication log files.

It extracts important information such as timestamps, usernames, IP addresses, and login statuses.

It also generates a summary of successful logins, failed logins, and malformed log entries.

## Features

- Reads authentication log files.
- Extracts information using Regular Expressions (Regex).
- Stores parsed records using Python dictionaries and lists.
- Counts successful and failed login attempts.
- Detects and skips malformed log entries.
- Displays a summary report.

## Technologies Used

- Python
- Regular Expressions (Regex)
- File Handling
- Lists and Dictionaries

## Project Structure

LogSentry/
│
├── sample_auth.log
├── logsentry.py
└── README.md

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   python logsentry.py

## Sample Output

===== LOGSENTRY REPORT =====

Total lines: 51
Valid logs: 50
Successful logins: 31
Failed logins: 19
Malformed lines: 1

## Ethical and Legal Notice

This project uses generated sample authentication logs for educational purposes only.

Only analyze log files from systems you own or have explicit permission to access.

Unauthorized access, scanning, or attacks against systems are illegal.

## Learning Outcomes

- Python file handling
- Regular Expressions
- Data extraction
- Lists and dictionaries
- Basic log analysis
- Error handling
