# Python Log Analyzer – Security Monitoring Tool

## Overview
This project is a Python-based log analysis tool designed to simulate how Security Operations Centre (SOC) teams monitor Linux authentication logs for suspicious activity. The tool parses SSH authentication logs, detects brute-force style login attempts, and flags potentially compromised accounts based on behavioural patterns.

## Features
- Parses Linux-style `auth.log` files
- Counts failed login attempts per IP address
- Detects potential brute-force attacks using threshold-based alerting
- Flags suspicious behaviour where an IP has multiple failed attempts followed by a successful login
- Outputs clear alerts and summary statistics
- Designed using a modular, SOC-style pipeline architecture

## Why This Matters
Log analysis is a core responsibility of security analysts and SOC teams. This project demonstrates how Python can be used to transform raw log data into actionable security insights, supporting data-driven detection and incident response.

## Technologies Used
- Python 3
- Standard libraries (`os`, `csv`)
- Linux authentication log format

## Example Use Case
A security analyst uses this tool to quickly identify IP addresses attempting credential brute-force attacks or successfully logging in after repeated failures, allowing early investigation and response.

## Future Improvements
- Time-based detection windows
- Integration with SIEM tools
- Real-time log monitoring

