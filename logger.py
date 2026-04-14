import logging
import os

LOG_FILE = "sent_emails.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def log_email(to_email: str, subject: str, status: str):
    """Logs the status of a sent email."""
    if status == "SUCCESS":
        logging.info(f"Email sent successfully to: {to_email} | Subject: '{subject}'")
    else:
        logging.error(f"Failed to send email to: {to_email} | Subject: '{subject}'")
