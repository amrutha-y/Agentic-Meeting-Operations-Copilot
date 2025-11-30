from loguru import logger
class JiraTool:
    def __init__(self, base_url=None, email=None, token=None):
        pass
    def create_jira_task(self, summary, assignee=None, due_date=None):
        logger.info(f'JiraTool: mocked create issue: {summary}')
        return {'issue_key': 'DEMO-1', 'summary': summary}
