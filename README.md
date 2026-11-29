
# Security Log Analyzer

A Python-based security log analysis project designed to identify suspicious SSH authentication activity and demonstrate practical DevSecOps security controls using GitHub Actions.

The project analyzes SSH authentication logs, counts failed login attempts, and detects potential brute-force activity using configurable thresholds and time windows.

It also implements automated testing, security scanning, and branch protection as part of a secure development workflow.

> **Project Status:** Educational DevSecOps project. Not intended for production deployment without further hardening and validation.

## Features

### Security Log Analysis

- Parse sample SSH authentication logs.
- Identify failed SSH password authentication attempts.
- Extract source IPv4 addresses.
- Count failed login attempts per IP address.
- Display results in the terminal.

### Brute-Force Detection

- Detect potentially suspicious repeated SSH login failures.
- Apply configurable detection thresholds.
- Use configurable time windows.
- Track failed attempts separately for each source IP.
- Generate console-based security alerts.
- Avoid generating multiple alerts for the same IP during one analysis run.

### DevSecOps Integration

- Automated Python unit testing.
- GitHub Actions continuous integration.
- Static Application Security Testing (SAST) using Bandit.
- Secrets scanning using Gitleaks.
- Software Composition Analysis (SCA) using pip-audit.
- Branch protection through GitHub Rulesets.
- Required CI checks before merging into the protected branch.

## Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Version Control | Git |
| Repository Hosting | GitHub |
| CI Automation | GitHub Actions |
| Unit Testing | Python unittest |
| SAST | Bandit |
| Secrets Scanning | Gitleaks |
| SCA | pip-audit |
| Branch Protection | GitHub Rulesets |

## Project Structure

```text
security-log-analyzer/
|
|-- src/
|   |-- analyzer.py
|
|-- tests/
|   |-- test_analyzer.py
|
|-- sample_logs/
|   |-- ssh_sample.txt
|
|-- .github/
|   |-- workflows/
|       |-- python-tests.yml
|       |-- security-scans.yml
|
|-- .gitignore
|-- requirements-dev.txt
|-- README.md
```

## How It Works

### 1. Log Parsing

The analyzer reads SSH authentication logs and searches for failed password authentication events.

It extracts the source IPv4 address from matching log entries and counts the number of failed attempts associated with each address.

### 2. Brute-Force Detection

The detection function examines failed authentication attempts within a configurable time window.

Default configuration:

| Parameter | Default Value |
|-----------|---------------|
| Failed Login Threshold | 3 attempts |
| Detection Window | 5 minutes |
| Detection Scope | Per source IP |
| Alert Output | Terminal |

A potential brute-force alert is generated when an IP reaches the configured threshold within the time window.

The implementation uses Python's `deque` and `defaultdict` to maintain recent failed attempts for each IP address.

Detection results represent suspicious activity rather than confirmed attacks.

## Installation

### Prerequisites

- Python 3 (Python 3.12 is used in CI)
- Git
- A terminal or Git Bash environment

### 1. Clone the Repository

```bash
git clone https://github.com/Abdelrhmansalah78/security-log-analyzer.git
cd security-log-analyzer
```

### 2. Run the Analyzer

The analyzer currently uses only Python standard-library modules, so no additional runtime packages are required.

Run it from the project root:

```bash
python src/analyzer.py
```

The script reads the included sample log file and displays failed login statistics and potential brute-force alerts.

## Example Output
Based on the included synthetic SSH log sample, the analyzer reports four failed login attempts across two source IP addresses.

```text
=== SSH Security Log Analysis ===
Total Failed Attempts: 4

=== Security Alerts ===
[ALERT] Possible SSH brute-force: 192.0.2.10 - 3 failed attempts
```

The sample IP addresses belong to documentation address ranges and do not represent real attackers.
The project uses Python's built-in `unittest` framework.

Current tests cover:

- Counting failed login attempts.
- Excluding successful authentication events.
- Detecting repeated failures within the configured time window.
- Avoiding alerts when failures occur outside the configured time window.

Run tests locally:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions also executes these tests automatically for pull requests targeting `main` and pushes to `main`.

## CI/CD and Security Scanning

The project uses GitHub Actions to automate testing and security checks.

Four CI jobs are configured:

| Check | Tool | Purpose |
|-------|------|---------|
| Unit Tests | Python unittest | Validate implemented functionality |
| SAST | Bandit | Identify potential security issues in Python source code |
| Secrets Scanning | Gitleaks | Detect possible exposed secrets |
| SCA | pip-audit | Identify known vulnerabilities in declared development dependencies |

The jobs execute through GitHub Actions when a pull request targets `main` or changes are pushed to `main`.

### Static Application Security Testing

Bandit analyzes the Python source code for potential security issues.

Run locally after installing the development requirements:

```bash
python -m pip install -r requirements-dev.txt
python -m bandit -r src
```

### Secrets Scanning

Gitleaks scans Git history for potential secrets and credentials.

The CI workflow uses the Gitleaks GitHub Action with repository history available for scanning.

Secrets detection helps reduce the risk of accidentally committing sensitive information, but it does not replace proper secrets management.

### Software Composition Analysis

The project uses pip-audit to identify known vulnerabilities affecting declared Python development dependencies.

Install the audit tool locally:

```bash
python -m pip install pip-audit==2.10.1
```

Run the dependency scan:

```bash
python -m pip_audit -r requirements-dev.txt
```
The development requirements include Bandit, and pip-audit checks the declared dependency and its resolved dependency tree.

## Branch Protection and Security Gates

The `main` branch is protected using a GitHub Ruleset.

The protection configuration includes:
- Prevention of force pushes.
- Protection against branch deletion.
- Resolution of review conversations before merging.
- Validation against the latest target branch state.

These controls help prevent changes from being merged before required checks have passed.
Branch protection was tested using a dedicated temporary branch containing an intentionally failing unit test.

During verification:

- The Python unit test failed as expected.
- Bandit SAST passed.
- Gitleaks Secrets Scan passed.
- GitHub disabled the pull request merge action.

The test demonstrated that a failing required status check could block merging into the protected branch.

The temporary test branch was subsequently removed without merging the intentionally failing test into `main`.

## Security Considerations

This project demonstrates security practices across the software development lifecycle.

Implemented controls include:

- Automated functional testing.
- Static source code security scanning.
- Git history secrets scanning.
- Known dependency vulnerability auditing.
- Protected branch workflows.
- Required CI validation before merging.

Security scans complement manual code review and security testing. Passing the configured checks does not guarantee the absence of vulnerabilities.

## Current Limitations

The analyzer is an educational implementation with known limitations:

- Supports the provided SSH log format, not every SSH authentication log format.
- Expects log entries to be chronologically ordered.
- Does not fully handle year boundaries or time zones.
- Uses simplified IPv4 extraction without comprehensive address validation.
- Does not currently support IPv6 detection.
- Generates at most one alert per source IP during an analysis run.
- Uses terminal-based output rather than structured reports.
- Has limited automated test coverage.
- Uses synthetic log data for demonstration and testing.
- Does not provide production-ready alerting, monitoring, or incident response integration.

## Future Improvements

Potential improvements include:

- More robust SSH log parsing and timestamp handling.
- IPv6 address support.
- Structured JSON security reports.
- Command-line arguments for custom log files.
- Expanded unit tests and edge-case coverage.
- Improved detection logic and alert management.
- Integration with centralized logging or SIEM platforms.
- Additional dependency and security policy controls.

## Learning Outcomes

This project demonstrates hands-on experience with:

- Git branching and merging.
- Pull request workflows.
- GitHub Actions CI.
- Python automation.
- Automated unit testing.
- Security log analysis fundamentals.
- Basic brute-force detection.
- SAST integration.
- Secrets scanning.
- Software Composition Analysis.
- Branch protection and CI enforcement.

The focus is on understanding how security controls can be integrated into a software development workflow rather than treating security testing as a separate final step.

## Disclaimer

This project is intended for educational and demonstration purposes.

Detection results should be investigated before concluding that malicious activity has occurred.

The tool has not been validated for production security monitoring.

---

**Author:** [Abdelrhman Salah](https://github.com/Abdelrhmansalah78)

### Security Gate Verification


- Pull requests required before merging.
- Required CI status checks.

A successful audit indicates that no known vulnerabilities were identified in the audited dependencies at the time of scanning. It does not guarantee that every dependency is secure.


The analyzer itself currently has no third-party runtime dependencies.


## Automated Testing


192.0.2.10: 3 failed attempts
203.0.113.15: 1 failed attempts

ء
