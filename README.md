
# Security Log Analyzer

A Python-based security tool for analyzing SSH authentication logs and detecting suspicious failed login activity.

## Features

- Parse sample SSH authentication logs.
- Count failed login attempts per IPv4 address.
- Detect potential SSH brute-force activity.
- Support configurable detection thresholds and time windows.
- Generate console-based security alerts.
- Run automated unit tests through GitHub Actions.

## Detection Rule

Default configuration:

- Threshold: 3 failed login attempts
- Time window: 5 minutes
- Scope: Per source IP address

An alert is generated when the threshold is reached within the configured time window.

Alerts indicate suspicious activity, not confirmed attacks.

## Tech Stack

- Python 3
- Git & GitHub
- GitHub Actions
- Python unittest

## Installation

Clone the repository:

```bash
git clone https://github.com/Abdelrhmansalah78/security-log-analyzer.git
cd security-log-analyzer
```

## Usage

Run the analyzer from the project root:

```bash
python src/analyzer.py
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

## CI/CD

GitHub Actions automatically runs Python unit tests on pull requests targeting `main` and pushes to `main`.

## Security Considerations

- Uses synthetic SSH log data for demonstration.
- Environment files and local log files are excluded through `.gitignore`.
- Alerts require investigation before classifying activity as malicious.

## Current Limitations

- Supports the provided SSH log format, not all SSH log formats.
- Assumes logs are chronologically ordered.
- Does not fully handle year boundaries or time zones.
- IPv4 extraction does not perform full address validation.
- Generates at most one alert per IP during an analysis run.
- Intended for educational and demonstration purposes.

## Roadmap

- Improve SSH log parsing and timestamp handling.
- Add structured JSON security reports.
- Expand automated test coverage.
- Integrate security scanning into CI/CD.

