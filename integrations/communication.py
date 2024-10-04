import os
import logging
from twilio.rest import Client as TwilioClient
import requests

def send_sms(deadline, rule):
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    from_phone = os.getenv('TWILIO_FROM')
    client = TwilioClient(account_sid, auth_token)
    body = f"Reminder: {deadline['label']} is due on {deadline['date']}."
    client.messages.create(body=body, from_=from_phone, to=rule['recipient'])
    logging.info(f"Sent SMS to {rule['recipient']} for {deadline['id']}")

def send_email(deadline, rule):
    # For GoHighLevel, you may use their Email API endpoint or fallback to another provider
    # Example uses a placeholder GoHighLevel webhook
    gohighlevel_api_url = os.getenv('GOHIGHLEVEL_EMAIL_WEBHOOK')
    payload = {
        "to": rule['recipient'],
        "subject": f"Reminder: {deadline['label']}",
        "text": f"Reminder: {deadline['label']} is due on {deadline['date']}."
    }
    r = requests.post(gohighlevel_api_url, json=payload)
    r.raise_for_status()
    logging.info(f"Sent email to {rule['recipient']} for {deadline['id']}")

