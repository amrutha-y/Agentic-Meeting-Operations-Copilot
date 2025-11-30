from loguru import logger
class SlackTool:
    def __init__(self, bot_token=None, default_channel='#general'):
        self.default_channel = default_channel
    def post_slack_message(self, channel, text):
        logger.info(f'SlackTool: mocked post to {channel}: {text[:120]}')
        return {'ok': True}
