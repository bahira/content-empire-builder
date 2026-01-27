from github import Github
import config

g = Github(config.GITHUB_TOKEN)
repo = g.get_repo(config.REPO_NAME)

def create_task(title, body):
    issue = repo.create_issue(title=title, body=body)
    return issue.number

def update_task(task_id, status, comment=""):
    issue = repo.get_issue(task_id)
    issue.create_comment(f"Status: {status}\n{comment}")
    if status == "Completed":
        issue.edit(state="closed")