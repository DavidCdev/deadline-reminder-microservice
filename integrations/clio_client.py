import os
import httpx
import logging

# Placeholder: insert complete OAuth flow here for production
CLIO_BASE_URL = "https://api.clio.com/api/v4/"
CLIO_TOKEN = os.getenv("CLIO_ACCESS_TOKEN")  # Securely manage this in production!


def fetch_deadlines():
    """Fetch deadlines from Clio. Return list of dicts with fields: id, date, ..."""
    headers = {"Authorization": f"Bearer {CLIO_TOKEN}"}
    params = {"type": "calendar_entry", "fields": "id,due_at,label"}
    r = httpx.get(f"{CLIO_BASE_URL}calendar_entries", headers=headers, params=params)
    r.raise_for_status()
    entries = r.json()["data"]
    logging.info(f"Fetched {len(entries)} deadlines from Clio")
    return [{"id": e["id"], "date": e["due_at"], "label": e["label"]} for e in entries]

