from loguru import logger

def evaluate(summary, actions, thresholds=None):
    thresholds = thresholds or {"min_key_points": 1, "max_actions_without_owner": 1}
    report = {"ok": True, "issues": []}
    if len(summary.get('key_points', [])) < thresholds['min_key_points']:
        report['ok'] = False
        report['issues'].append('Too few key points in summary')
    no_owner = sum(1 for a in actions if not a.get('owner'))
    if no_owner > thresholds['max_actions_without_owner']:
        report['ok'] = False
        report['issues'].append(f"{no_owner} actions without owners")
    logger.info(f"EvaluatorAgent: {report}")
    return report
