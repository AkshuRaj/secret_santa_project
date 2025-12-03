# backend/mailer.py
import os
import smtplib
import time
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

class Mailer:
    def send(self, to_email, subject, html):
        if not EMAIL or not PASSWORD:
            raise RuntimeError("Email credentials missing in .env")

        msg = EmailMessage()
        msg["From"] = EMAIL
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.add_alternative(html, subtype="html")

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as s:
            s.starttls()
            s.login(EMAIL, PASSWORD)
            s.send_message(msg)

        time.sleep(1)
