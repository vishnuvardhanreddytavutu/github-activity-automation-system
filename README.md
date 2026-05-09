# GitHub Activity Automation System

## Overview
This project automates GitHub activity using Python and GitHub REST API.

It includes:
- Daily Commit Agent
- Project Creator Agent

The system automatically creates commits and generates repositories to keep GitHub activity active.

---

# Features

## Daily Commit Agent
- Fetches GitHub repositories
- Avoids archived/forked repositories
- Random repository selection
- Avoids same repository repeatedly
- Creates 1–3 commits automatically
- Supports `--force` flag

## Project Creator Agent
- Creates public GitHub repositories
- Prevents duplicate project creation
- Supports multiple project names
- Uses configurable settings

## Shared Features
- YAML configuration
- Kill switch
- Logging support
- Environment variable security
- State persistence

---

# Project Structure

```text
github-activity-automation/
│
├── daily_commit.py
├── project_creator.py
├── github_api.py
├── utils.py
├── config.yaml
├── state.json
├── .env
├── .gitignore
├── README.md
├── requirements.txt
│
├── logs/
│   └── app.log
```

---

# Requirements

- Python 3.10+
- Git
- GitHub account
- GitHub Personal Access Token

---

# Installation

## Clone Repository

```bash
git clone <your-repository-url>
```

## Open Project

```bash
cd github-activity-automation
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# GitHub Token Setup

1. Open GitHub Settings
2. Generate Personal Access Token
3. Select `repo` permission
4. Copy token

Create `.env` file:

```env
GITHUB_TOKEN=your_token_here
```

---

# Configuration

Edit:

```text
config.yaml
```

Example:

```yaml
github:
  tracking_file: ".contributions"

daily_commit:
  min_commits: 1
  max_commits: 3

project_creator:
  languages:
    - python
    - javascript

  project_names:
    - weather-app
    - task-manager

kill_switch: false
```

---

# Running Daily Commit Agent

## Normal Run

```bash
python daily_commit.py
```

## Force Run

```bash
python daily_commit.py --force
```

---

# Running Project Creator Agent

```bash
python project_creator.py
```

---

# Kill Switch

Enable in:

```yaml
kill_switch: true
```

When enabled, agents stop execution immediately.

---

# Logging

Logs are stored in:

```text
logs/app.log
```

---

# Troubleshooting

## ModuleNotFoundError

Install dependencies:

```bash
pip install -r requirements.txt
```

## GitHub Token Error

Check `.env` token value.

## Permission Error

Ensure token has `repo` permission.

---

# Technologies Used

- Python
- GitHub REST API
- Requests
- PyYAML
- python-dotenv

---

# Author

Vishnuvardhan Reddy