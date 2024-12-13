# Google Sheets Templates

## reminder_rules Sheet

| id   | type           | days_before | channel | recipient          |
|------|----------------|-------------|---------|--------------------|
| 1001 | court_filing   | 2           | email   | user@example.com   |
| 1002 | court_hearing  | 1           | sms     | +15555550123       |

- `id`: Unique rule ID
- `type`: Type of Clio event/matter
- `days_before`: Number of days before deadline to send reminder
- `channel`: "email" or "sms"
- `recipient`: Email or phone number

## reminder_log Sheet

| send_key           | sent_at              | success | info |
|--------------------|----------------------|---------|------|
| 123abc|1001        | 2024-06-05T01:20:00  | TRUE    |      |

- `send_key`: Unique "event id | rule id" combination
- `sent_at`: Timestamp (UTC, ISO8601)
- `success`: TRUE/FALSE
- `info`: Optional error/debug info

