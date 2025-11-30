from loguru import logger
class NotionTool:
    def __init__(self, api_key=None, database_id=None):
        self.api_key = api_key
        self.database_id = database_id

    def create_or_update_notion(self, summary):
        logger.info('NotionTool: mocked create_or_update_notion')
        return {'page_id':'demo-page-1', 'title': summary.get('title')}
