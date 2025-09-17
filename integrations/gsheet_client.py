import os
import logging
from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
from datetime import datetime

GSHEET_ID = os.getenv('GSHEET_ID')
RULES_RANGE = os.getenv('GSHEET_RULES_RANGE', 'reminder_rules!A2:E100')
LOG_RANGE = os.getenv('GSHEET_LOG_RANGE', 'reminder_log!A2:E')
GSHEET_CREDENTIALS_FILE = os.getenv('GSHEET_CREDENTIALS_FILE', 'gsheet-creds.json')

SCOPE = ['https://www.googleapis.com/auth/spreadsheets']


def get_service():
    creds = Credentials.from_service_account_file(GSHEET_CREDENTIALS_FILE, scopes=SCOPE)
    service = build('sheets', 'v4', credentials=creds)
    return service.spreadsheets()

def get_reminder_rules():
    sheet = get_service()
    result = sheet.values().get(spreadsheetId=GSHEET_ID, range=RULES_RANGE).execute()
    rows = result.get('values', [])
    rules = []
    for row in rows:
        # Assumes cols: id, type, days_before, channel, recipient
        if len(row) < 5:
            continue
        rules.append({
            'id': row[0],
            'type': row[1],
            'days_before': row[2],
            'channel': row[3],
            'recipient': row[4]
        })
    logging.info(f"Loaded {len(rules)} rules from Google Sheet")
    return rules

def was_already_sent(send_key):
    sheet = get_service()
    result = sheet.values().get(spreadsheetId=GSHEET_ID, range=LOG_RANGE).execute()
    rows = result.get('values', [])
    for row in rows:
        if row and row[0] == send_key:
            return True
    return False

def log_send(send_key, success, info=None):
    sheet = get_service()
    now = datetime.utcnow().isoformat()
    row = [send_key, now, str(success), info or ""]
    sheet.values().append(
        spreadsheetId=GSHEET_ID,
        range=LOG_RANGE,
        valueInputOption="RAW",
        body={"values": [row]}
    ).execute()
    logging.info(f"Logged send {send_key} to sheet")

