
# Security Log Analyzer

A Python-based security log analysis project that identifies suspicious SSH authentication activity and demonstrates the integration of security controls into a practical DevSecOps workflow.

The project analyzes SSH authentication logs, counts failed login attempts, and detects potential brute-force activity using configurable thresholds and time windows.

It also integrates automated unit testing, Static Application Security Testing (SAST), secrets scanning, Software Composition Analysis (SCA), and branch protection using GitHub Actions.

> **Project Status:** Educational DevSecOps project. The analyzer is not intended for production security monitoring without further development, hardening, and validation.

---

## Features

### Security Log Analysis

- Parse sample SSH authentication logs.
- Identify failed SSH password authentication attempts.
- Extract source IPv4 addresses.
- Count failed login attempts per IP address.
- Display authentication failure statistics in the terminal.

### Brute-Force Detection

- Detect potentially suspicious repeated SSH login failures.
- Support configurable detection thresholds and time windows.
- Track failed attempts separately for each source IP.
- Generate console-based security alerts.
- Avoid duplicate alerts for the same IP during a single analysis run.

### DevSecOps Integration

- Automated Python unit testing.
- GitHub Actions continuous integration.
- SAST using Bandit.
- Secrets scanning using Gitleaks.
- Dependency vulnerability scanning using pip-audit.
- Branch protection using GitHub Rulesets.
- Required CI status checks before merging.

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3 |
| Version Control | Git |
| Repository Hosting | GitHub |
| CI Automation | GitHub Actions |
| Unit Testing | Python unittest |
| SAST | Bandit |
| Secrets Scanning | Gitleaks |
| SCA | pip-audit |
| Branch Protection | GitHub Rulesets |

---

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

---

## How It Works

### 1. SSH Log Parsing

The analyzer reads SSH authentication logs and searches for entries containing failed password authentication events.

It extracts source IPv4 addresses from matching entries and counts failed authentication attempts for each address.

The `analyze_logs()` function uses Python's `Counter` to track failed login attempts.

### 2. Brute-Force Detection

The `detect_brute_force()` function evaluates repeated failed authentication attempts within a configurable time window.

**Default detection configuration:**

| Parameter | Value |
|-----------|-------|
| Failed Login Threshold | 3 attempts |
| Detection Window | 5 minutes |
| Detection Scope | Per source IP |
| Alert Output | Terminal |

When an IP address reaches the configured number of failed login attempts within the detection window, the analyzer generates a potential brute-force alert.

The implementation uses Python's `defaultdict`, `deque`, and `datetime` modules to track recent authentication attempts.

Thresholds and time windows can be adjusted when calling the detection function programmatically.

**Important:** An alert indicates suspicious activity, not a confirmed attack.

---

## Installation

### Prerequisites

- Python 3
- Git
- A terminal or Git Bash environment

GitHub Actions currently uses Python 3.12 for automated checks.

### 1. Clone the Repository

```bash
git clone https://github.com/Abdelrhmansalah78/security-log-analyzer.git
cd security-log-analyzer
```

### 2. Run the Analyzer

The application uses Python standard-library modules and does not require additional third-party runtime packages.

From the project root, execute:

```bash
python src/analyzer.py
```

The analyzer reads the included synthetic SSH log file and displays failed authentication statistics and potential brute-force alerts.

---

## Example Output

The included sample log contains four failed authentication attempts across two source IP addresses.

```text
=== SSH Security Log Analysis ===
Total Failed Attempts: 4
192.0.2.10: 3 failed attempts
203.0.113.15: 1 failed attempts

=== Security Alerts ===
[ALERT] Possible SSH brute-force: 192.0.2.10 - 3 failed attempts
```

The sample IP addresses belong to reserved documentation ranges and do not represent real attackers.

---

## Automated Testing

The project uses Python's built-in `unittest` framework to validate its implemented functionality.

Current automated tests cover:

1. Counting failed SSH login attempts.
2. Excluding successful authentication events.
3. Detecting repeated failures within the configured time window.
4. Avoiding alerts when failures occur outside the configured time window.

Run all unit tests locally:

```bash
python -m unittest discover -s tests -v
```

The same unit tests run automatically through GitHub Actions on pull requests targeting `main` and pushes to `main`.

---

## CI/CD and Security Scanning

The project uses GitHub Actions to integrate automated testing and security checks into the development workflow.

Four CI jobs are configured across two workflow files:

| Check | Tool | Purpose |
|-------|------|---------|
| Unit Tests | Python unittest | Validate implemented application behavior |
| SAST | Bandit | Identify potential security issues in Python source code |
| Secrets Scanning | Gitleaks | Detect potential secrets committed to Git history |
| SCA | pip-audit | Identify known vulnerabilities in declared development dependencies |

### CI Workflow

```text
Developer
    |
    v
Feature Branch
    |
    v
Pull Request to main
    |
    +------------------------+
    |                        |
    v                        v
Python Unit Tests        Security Scans
    |                        |
    |                  +-----+-----+
    |                  |     |     |
    |                  v     v     v
    |                SAST  Secrets SCA
    |                  |     |     |
    +------------------+-----+-----+
                       |
                       v
              Required CI Checks
                       |
                       v
               Branch Protection
                       |
                       v
                 Merge to main
```

The checks run automatically when a pull request targets `main` or changes are pushed to `main`.

### 1. Static Application Security Testing (SAST)

Bandit scans Python source code for patterns associated with potential security vulnerabilities.

Install the declared development requirements:

```bash
python -m pip install -r requirements-dev.txt
```

Run Bandit locally:

```bash
python -m bandit -r src
```

The `-r` option enables recursive scanning of the specified directory.

**Security objective:** Identify potential security issues early in the development lifecycle.

### 2. Secrets Scanning

Gitleaks scans Git history for potential exposed credentials, API keys, tokens, and other sensitive information.

The CI workflow uses the Gitleaks GitHub Action with full repository history available for scanning.

**Security objective:** Reduce the risk of accidentally exposing sensitive information through version control.

Secrets scanning complements secure credential handling and does not replace proper secrets management.

### 3. Software Composition Analysis (SCA)

The project uses pip-audit to check declared Python development dependencies for known vulnerabilities.

The analyzer itself currently has no third-party runtime dependencies.

The `requirements-dev.txt` file declares Bandit as a development security dependency.

Install pip-audit locally:

```bash
python -m pip install pip-audit==2.10.1
```

Run a dependency audit:

```bash
python -m pip_audit -r requirements-dev.txt
```

The audit evaluates the declared development dependency and its resolved dependency tree.

**Security objective:** Identify known vulnerabilities in third-party dependencies before changes are merged.

A successful audit indicates that no known vulnerabilities were identified in the audited dependencies at the time of scanning. It does not guarantee that all dependencies are free from vulnerabilities.

---

## Branch Protection and Security Gates

The `main` branch is protected using a GitHub Ruleset.

The branch protection configuration includes:

- Pull requests required before merging.
- Required CI status checks.
- Prevention of force pushes.
- Protection against branch deletion.
- Resolution of review conversations before merging.
- Validation against the latest target branch state.

These controls help prevent unverified changes from being merged into the protected branch.

### Required Security Checks

The project uses the following CI checks:

- Python Tests
- Bandit SAST
- Gitleaks Secrets Scan
- pip-audit SCA

The project's GitHub Ruleset determines which checks must pass before a pull request can be merged.

### Security Gate Verification

Branch protection was tested using a dedicated temporary feature branch containing an intentionally failing Python unit test.

During verification:

1. A temporary test branch was created.
2. An intentionally failing unit test was committed.
3. A pull request was opened against `main`.
4. The Python unit test failed as expected.
5. Bandit SAST passed.
6. Gitleaks Secrets Scan passed.
7. GitHub blocked the pull request from being merged.

This demonstrated that a failing required CI check could prevent changes from reaching the protected branch.

The experimental pull request was closed, and the temporary test branch was deleted without merging the failing test into `main`.

---

## Security Considerations

This project demonstrates several security practices across the Secure Software Development Lifecycle (Secure SDLC).

Implemented security controls include:

- Automated functional testing.
- Static application security testing.
- Git history secrets scanning.
- Known dependency vulnerability scanning.
- Protected branch workflows.
- Required CI validation before merging.

These controls support a shift-left security approach by identifying potential issues during development rather than relying exclusively on testing after deployment.

Automated tools complement manual security review and testing.

**Passing security checks does not guarantee that an application is secure.**

---

## Current Limitations

The analyzer is an educational implementation with the following known limitations:

- Supports the provided SSH log format rather than every SSH authentication log format.
- Assumes log entries are chronologically ordered.
- Does not fully handle year boundaries or time zones.
- Uses simplified IPv4 extraction without comprehensive IP address validation.
- Does not currently support IPv6 detection.
- Generates at most one alert per source IP during an analysis run.
- Uses terminal-based output rather than structured security reports.
- Has limited automated test coverage.
- Uses synthetic log data for testing and demonstration.
- Does not provide production-ready alerting or incident response capabilities.
- Does not currently integrate with centralized logging or SIEM platforms.

These limitations should be addressed and evaluated before considering the analyzer for real-world monitoring.

---

## Future Improvements

Potential future enhancements include:

- More robust SSH log parsing.
- Improved timestamp and year-boundary handling.
- IPv6 support.
- Command-line arguments for custom input files and detection settings.
- Structured JSON security reports.
- Expanded unit tests and edge-case coverage.
- Improved alert generation and management.
- Integration with centralized logging platforms.
- SIEM integration.
- Additional security policy and dependency controls.

---

## Learning Outcomes

This project provided practical experience with:

- Git fundamentals and branching workflows.
- Pull requests, merging, and version control.
- GitHub Actions CI.
- Python-based security log analysis.
- Basic SSH brute-force detection.
- Automated unit testing.
- SAST integration using Bandit.
- Secrets scanning using Gitleaks.
- Software Composition Analysis using pip-audit.
- Branch protection and required CI checks.
- Security gate testing and verification.
- Technical documentation for GitHub projects.

The project emphasizes integrating security into the development workflow rather than treating security as a separate final testing phase.

---

## Disclaimer

This project is intended for educational and demonstration purposes.

Detection results should be investigated before classifying activity as malicious.

The analyzer has not been validated for production security monitoring.

---

**Author:** [Abdelrhman Salah](https://github.com/Abdelrhmansalah78)
