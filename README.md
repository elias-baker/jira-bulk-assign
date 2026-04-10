
# Jira Bulk Assign Script

## Features
- Bulk assign Jira tickets to DevOps-Bot
- Reads issue list from CSV
- Generates CSV change log
- Error handling & reporting

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Configure credentials in config.py

3. Prepare input_issues.csv

## Run

python main.py

## Output

- change_log.csv

## Notes

- Replace accountId with real Jira user ID
- Requires Jira API token
