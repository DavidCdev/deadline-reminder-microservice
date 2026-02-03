import logging
from src.integrations.clio_client import fetch_deadlines
from src.integrations.gsheet_client import get_reminder_rules, log_send, was_already_sent
from src.integrations.communication import send_email, send_sms
from src.util import retry_on_failure
from datetime import datetime, timedelta

@retry_on_failure(max_attempts=3, wait_time=5)
def process_deadlines():
    logging.info('Starting deadline processing...')
    try:
        deadlines = fetch_deadlines()
        rules = get_reminder_rules()
    except Exception as e:
        logging.error(f'Error fetching data: {e}')
        return

    for deadline in deadlines:
        for rule in rules:
            if rule_applies(deadline, rule):
                send_key = f"{deadline['id']}|{rule['id']}"  # unique event+rule identifier
                if was_already_sent(send_key):
                    logging.info(f"Already reminded for {send_key}")
                    continue
                try:
                    if rule["channel"] == "sms":
                        send_sms(deadline, rule)
                    else:
                        send_email(deadline, rule)
                    log_send(send_key, success=True, info=None)
                    logging.info(f"Reminder sent for {send_key}")
                except Exception as e:
                    log_send(send_key, success=False, info=str(e))
                    logging.error(f"Error sending reminder for {send_key}: {e}")

def rule_applies(deadline, rule):
    # Placeholder implement: Check rule deadline type, offset, and other criteria
    due_datetime = datetime.fromisoformat(deadline['date'])
    reminder_time = due_datetime - timedelta(days=int(rule.get('days_before', 0)))
    now = datetime.utcnow()
    if now >= reminder_time and now < due_datetime:
        return True
    return False


