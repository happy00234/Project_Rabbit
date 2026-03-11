import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")


def send_email(receiver_email, summary):

    msg = EmailMessage()

    msg["Subject"] = "AI Sales Insight Report"
    msg["From"] = EMAIL_USER
    msg["To"] = receiver_email

    msg.set_content(f"""
Hello,

Your sales dataset has been processed successfully.

Executive Summary:

{summary}

Regards,
Sales Insight Automator
""")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_USER, EMAIL_PASS)
            smtp.send_message(msg)

    except Exception as e:
        print("Email sending failed:", e)