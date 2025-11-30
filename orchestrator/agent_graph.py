from agents.transcription_agent import transcribe_from_text
from agents.notes_agent import summarize_meeting
from agents.action_agent import extract_actions
from agents.decision_agent import extract_decisions
from agents.evaluator_agent import evaluate
from agents.workflow_agent import execute_workflows
from memory.memory_bank import MemoryBank
from tools.notion_tool import NotionTool
from tools.jira_tool import JiraTool
from tools.slack_tool import SlackTool
from providers.llm_client import get_llm

def run_pipeline(transcript_text):
    llm = get_llm()
    segments = transcribe_from_text(transcript_text)
    notes = summarize_meeting(segments, llm)
    actions = extract_actions(segments, llm)
    decisions = extract_decisions(segments, llm)
    eval_report = evaluate(notes, actions)
    notion = NotionTool()
    jira = JiraTool()
    slack = SlackTool()
    tools = type('T', (), {
        'create_jira_task': jira.create_jira_task,
        'create_or_update_notion': notion.create_or_update_notion,
        'post_slack_message': slack.post_slack_message,
        'default_channel': slack.default_channel
    })()
    created = None
    if eval_report['ok']:
        created = execute_workflows(actions, decisions, notes, tools)
    mem = MemoryBank()
    mem.append_meeting(notes)
    return {'notes': notes, 'actions': actions, 'decisions': decisions, 'eval': eval_report, 'created': created}
