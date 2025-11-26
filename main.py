import os
import logging
from fastapi import FastAPI, BackgroundTasks
from dotenv import load_dotenv
from src.reminders import process_deadlines

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI()

@app.on_event("startup")
def on_startup():
    logging.info("Clio Deadline Reminder Microservice starting up...")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/run-sync")
def run_sync(background_tasks: BackgroundTasks):
    """Trigger a Clio sync and send reminders (usually run by scheduler)."""
    background_tasks.add_task(process_deadlines)
    return {"status": "sync triggered"}


