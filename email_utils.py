# email_utils.py
import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
ALERT_TO = os.getenv("ALERT_TO")

def send_email_alert(payload: dict):
    body = f"""
A campaign was deleted.

Campaign ID: {payload.get('campaign_id')}
Payload: {payload}
"""
    msg = MIMEText(body)
    msg["Subject"] = f"Campaign Deleted: {payload.get('campaign_id')}"
    msg["From"] = SMTP_USER
    msg["To"] = ALERT_TO

    # Use SSL if port 465, else try STARTTLS for 587
    if SMTP_PORT == 465:
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
    else:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
