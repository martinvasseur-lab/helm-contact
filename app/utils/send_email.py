import sendgrid
import os
from sendgrid.helpers.mail import *


RECIPIENT_EMAIL = "martin.vasseur27@gmail.com"
TEST_MODE = os.environ.get("TEST_MODE", "false").lower() == "true"

def send_email(name, from_email, subject, content):
    if TEST_MODE:
        print(f"[TEST MODE] from={from_email} subject={subject} content={content}")
        return
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
    body = f"From: {name} <{from_email}>\n\n{content}"
    mail = Mail(RECIPIENT_EMAIL, RECIPIENT_EMAIL, subject, body)
    mail.reply_to = ReplyTo(from_email, name)
    sg.client.mail.send.post(request_body=mail.get())