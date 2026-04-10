
import csv
from datetime import datetime

class CSVLogger:
    def __init__(self, filename):
        self.filename = filename

        with open(self.filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "issue_key", "old_assignee", "new_assignee", "status"])

    def log(self, issue_key, old, new, status):
        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().isoformat(),
                issue_key,
                old,
                new,
                status
            ])
