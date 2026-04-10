
from jira_client import JiraClient
from logger import CSVLogger
import csv

TARGET_ASSIGNEE = "DevOps-Bot"

def main():
    jira = JiraClient()
    logger = CSVLogger("change_log.csv")

    with open("input_issues.csv", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            issue_key = row["issue_key"]

            try:
                old_assignee = jira.get_assignee(issue_key)
                jira.assign_issue(issue_key, TARGET_ASSIGNEE)

                logger.log(issue_key, old_assignee, TARGET_ASSIGNEE, "SUCCESS")
                print(f"[✓] {issue_key} assigned to {TARGET_ASSIGNEE}")

            except Exception as e:
                logger.log(issue_key, "", TARGET_ASSIGNEE, f"FAILED: {str(e)}")
                print(f"[✗] {issue_key} failed: {str(e)}")

if __name__ == "__main__":
    main()
