import os
from flask import Blueprint, request, jsonify
import requests
import sendgrid
import os
from sendgrid.helpers.mail import *

contact = Blueprint('product', __name__, url_prefix="/contact")

RECIPIENT_EMAIL = "martin.vasseur27@gmail.com"


def send_email(from_email, subject, content):
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
    mail = Mail(from_email, RECIPIENT_EMAIL, subject, content)
    sg.client.mail.send.post(request_body=mail.get())

# --- Contact routes ---

@contact.route('/create', methods=["POST"])
def send_message():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    subject = data.get("subject", "").strip()
    content = data.get("content", "").strip()

    if not all([name, email, subject, content]):
        return jsonify({"msg": "name, email, subject, and content are required"}), 400

    try:
        send_email(email, subject, content)
    except Exception:
        return jsonify({"msg": "Failed to send email"}), 500

    return jsonify({"msg": "Email sent successfully"}), 200




