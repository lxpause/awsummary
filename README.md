# awsummary

[![CI](https://github.com/lxpause/awsummary/actions/workflows/scan.yml/badge.svg)](https://github.com/lxpause/awsummary/actions/workflows/scan.yml)
[![codecov](https://codecov.io/gh/lxpause/awsummary/branch/main/graph/badge.svg)](https://codecov.io/gh/lxpause/awsummary)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/github/license/lxpause/awsummary)
![Release](https://img.shields.io/github/v/release/lxpause/awsummary)


AWS inventory, reporting and audit CLI focused on DevSecOps best practices.

## Overview

awsummary is a Python CLI tool designed to inventory AWS resources, generate signed reports, and help identify operational, security and cost optimization opportunities.

The project follows a security-first approach:

* Least-privilege IAM policies
* No AWS credentials stored in the repository
* GitHub Actions authentication through OIDC
* Automated dependency scanning
* Automated security scanning
* Report signing (HMAC)
* Safe execution modes

## Goals

The long-term objective is to provide inventory and reporting capabilities for:

* EC2
* EBS volumes and snapshots
* S3
* RDS
* Lambda
* ELB / ALB
* IAM users and roles
* CloudWatch alarms

Supported report formats:

* Markdown
* HTML
* JSON
* CSV

Future audit rules include:

* Detached EBS volumes
* Orphaned snapshots
* Long-stopped EC2 instances
* Public S3 buckets
* Unused IAM users and roles

---

# Current Status

| Component                                         | Status      |
| ------------------------------------------------- | ----------- |
| README.md                                         | Done        |
| LICENSE                                           | Done        |
| Repository scaffold                               | In progress |
| pyproject.toml                                    | Done        |
| requirements.txt                                  | Done        |
| Structure src/                                    | In progress |
| CI (GitHub Actions)                               | In progress |
| IAM policy examples (iam/awsummary-readonly.json) | Not started |
| Core CLI scaffolding                              | In progress |
| src/awsummary/cli.py                              | In progress |
| src/awsummary/main.py                             | Done        |
| Inventory modules                                 |             |
| - EC2                                             | In progress |
| - S3                                              | Not started |
| - EBS & Snapshots                                 | Not started |
| - RDS                                             | Not started |
| - Lambda                                          | Not started |
| - ELB/ALB                                         | Not started |
| - IAM (users/roles)                               | Not started |
| - CloudWatch alarms                               | Not started |
| Audit rules (detectors)                           |             |
| - Detached EBS volumes                            | Not started |
| - Orphaned snapshots                              | Not started |
| - Stopped EC2 > X days                            | Not started |
| - Public S3 buckets                               | Not started |
| - Unused IAM principals                           | Not started |
| Cost estimation engine                            | Not started |
| Report generator (Markdown/HTML/JSON/CSV)         | In progress |
| Report signing (HMAC) & run metadata              | In progress |
| Safe-actions wrapper (simulate/force/approval)    | Not started |
| Tests (pytest)                                    | In progress |
| - test_cli.py                                     | Done        |
| - test_ec2.py                                     | Done        |
| - test_report.py                                  | Done        |
| AWS mocking tests (Stubber/moto)                  | Not started |
| Dependency & security scanning                    | In progress |
| Ruff                                              | In progress |
| Bandit                                            | In progress |
| pip-audit                                         | In progress |
| Dependabot                                        | Not started |
| Documentation                                     |             |
| - docs/security.md                                | Not started |
| - CONTRIBUTING.md                                 | Not started |
| - examples/report-sample.md                       | Not started |
| Web UI (static) / GitHub Pages                    | Not started |
| Example data / sample reports                     | Not started |

---

# Current Repository Layout

```text
awsummary/
├── LICENSE
├── README.md
├── pyproject.toml
├── requirements.txt
├── src/
│   └── awsummary/
│       ├── cli.py
│       ├── main.py
│       └── inventory/
│           └── ec2.py
└── tests/
    ├── test_cli.py
    ├── test_ec2.py
    └── test_report.py
```

---

# Development Setup

## Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

The editable installation is required because the project uses a `src/` layout.

---

# AWS Configuration

Development should use AWS profiles.

Configure a profile:

```bash
aws configure --profile awsummary-dev
```

Export the profile:

```bash
export AWS_PROFILE=awsummary-dev
export AWS_REGION=eu-west-1
```

Verify access:

```bash
aws sts get-caller-identity
```

## Security Requirements

Never:

* Commit AWS access keys
* Commit AWS secret keys
* Commit session tokens
* Store credentials inside source code
* Store credentials inside GitHub Actions secrets when OIDC is available

---

# Running Tests

Execute all tests:

```bash
pytest -v
```

Run a single test file:

```bash
pytest tests/test_ec2.py -v
```

---

# Security Scans

## Ruff

```bash
ruff check .
```

## Bandit

```bash
bandit -r src
```

## Dependency Audit

```bash
pip-audit
```

## Full Local Validation

```bash
ruff check . \
&& bandit -r src \
&& pip-audit \
&& pytest -v
```

---

# CI/CD Requirements

GitHub Actions must include:

* Ruff
* Bandit
* pip-audit
* pytest
* OIDC authentication
* Artifact generation (future)

Important:

Because the project uses a `src/` layout, workflows must install the package before running tests:

```bash
pip install -e .
```

Otherwise imports may fail during CI execution.

---

# Testing Strategy

Unit tests must not require access to a real AWS account.

Preferred approaches:

* botocore.stub.Stubber
* moto

Avoid:

* Real AWS API calls
* Shared test accounts
* Long-running integration tests in pull requests

Future inventory modules should support boto3 client injection to simplify mocking and testing.

---

# DevSecOps Principles

The project follows these principles:

* Least privilege IAM permissions
* Infrastructure visibility
* Secure defaults
* Reproducible reports
* Automated validation
* Dependency vulnerability scanning
* No hardcoded secrets
* CI authentication through OIDC

---

# Immediate Roadmap

1. Add `inventory/s3.py`
2. Add `report/generator.py`
3. Add report metadata support
4. Add HMAC report signing
5. Create `iam/awsummary-readonly.json`
6. Complete GitHub Actions workflow
7. Add AWS Stubber-based tests
8. Rename `main.py` to `__main__.py`
9. Add JSON output support
10. Add HTML report generation

---

# Notes for Future Contributors

Important implementation constraints:

* The project uses a `src/` layout.
* CI workflows must run `pip install -e .`.
* No AWS credentials may be committed.
* AWS tests should use mocks only.
* Reports should be deterministic whenever possible.
* Every new feature should include tests and security validation.
