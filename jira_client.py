
import requests
from requests.auth import HTTPBasicAuth
from config import JIRA_URL, EMAIL, API_TOKEN

class JiraClient:
    def __init__(self):
        self.auth = HTTPBasicAuth(EMAIL, API_TOKEN)
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    def get_assignee(self, issue_key):
        url = f"{JIRA_URL}/rest/api/3/issue/{issue_key}"
        response = requests.get(url, headers=self.headers, auth=self.auth)
        data = response.json()
        assignee = data["fields"]["assignee"]
        return assignee["displayName"] if assignee else "Unassigned"

    def assign_issue(self, issue_key, assignee_name):
        url = f"{JIRA_URL}/rest/api/3/issue/{issue_key}/assignee"

        payload = {
            "accountId": assignee_name  # Replace with actual accountId
        }

        response = requests.put(url, json=payload,
                                headers=self.headers,
                                auth=self.auth)

        if response.status_code not in [200, 204]:
            raise Exception(response.text)
