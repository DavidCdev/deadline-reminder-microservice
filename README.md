# Clio Deadline Reminder Microservice

This is a lightweight Python microservice built with FastAPI to automate legal deadline reminders. It securely integrates with Clio (OAuth 2.0) to pull calendar/deadline data, matches these dates with reminder rules specified in Google Sheets, and delivers reminders via email/SMS using GoHighLevel or Twilio APIs. All correspondence is logged in Google Sheets with deduplication and robust error handling.

## Features
- **FastAPI-based**: Lightweight, async-capable, and easily deployable.
- **Clio OAuth 2.0 Sync**: Securely pulls matter deadlines from Clio.
- **Dynamic Rules via Google Sheets**: Update reminder schedules/rules instantly—no redeploy required.
- **Email/SMS Delivery**: Supports GoHighLevel and Twilio for flexible communication channels.
- **Google Sheet Logging & Deduplication**: All sends logged, with duplication prevention for each event/reminder.
- **Minimal PII Storage**: Only logs event IDs and anonymized delivery hashes.
- **Robust Logging & Error Retrying**: Circuit-breaker style retries and structured error logs.

## Workflow
1. **Authenticate with Clio** (OAuth2.0):
   - Fetch deadlines/events from Clio based on an admin interval.
2. **Sync Rule Sheet from Google Sheets**:
   - Defines which events/matters need reminders, channels, and offsets (days/hours before deadline).
3. **Match Deadlines to Reminders**:
   - Business logic matches upcoming deadlines to applicable rules.
4. **Deduplicate Sends**:
   - Checks log in Google Sheets to ensure no duplicate sends per rule/event/user.
5. **Send Reminder**:
   - Triggers email/SMS via GoHighLevel or Twilio.
6. **Log Send & Errors**:
   - Logs results to a designated Google Sheet, including any errors for later review and retry.

## Configuration via Google Sheets
- **Reminder Rules Sheet**: Define rules (event types, lead times, contact info, channels).
- **Send Log Sheet**: The service appends all send attempts and status records here.
- **No redeploy necessary to change rules!**

## Setup & Configuration
1. Clone repository, create and fill in `.env` file (see `.env.example`) with all needed credentials (Clio, Twilio/GoHighLevel, Google API, etc).
2. Set up your Google Sheets (see `/config/sheets_template/` for column examples).
3. Run with:
   ```bash
   pip install -r requirements.txt
   uvicorn main:app
   ```

## Special Reliability Features
- **Retry logic** for all network interactions with exponential backoff.
- **Centralized, structured logging** of every run, warning, and error.
- **Minimal PII**: Does not persist personal contact info—only event IDs and reminder hashes logged.

---
Questions? See `/docs/` or open an issue!

