import os
from flask import Blueprint, request, jsonify
import os
from ..utils.send_email import send_email
from ..utils.auth import get_current_user
from ..models.contact import Contact
from .. import db


contact = Blueprint('contact', __name__, url_prefix="/contact")

# --- Contact routes ---

@contact.route('', methods=["GET"])
def list_contact():
    user_id,role=get_current_user(request)
    if not user_id:
        return jsonify({"msg": "Invalid or missing token"}), 401
    if role not in ("admin", "superadmin"):
        return jsonify({"msg": "Forbidden"}), 403
    contacts = Contact.query.all()
    return jsonify([{"id": c.id, "name": c.name, "email": c.email, "subject": c.subject, "content": c.content, "created_at": c.created_at.isoformat()} for c in contacts]), 200


@contact.route('', methods=["POST"])
def send_message():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    subject = data.get("subject", "").strip()
    content = data.get("content", "").strip()

    if not all([name, email, subject, content]):
        return jsonify({"msg": "name, email, subject, and content are required"}), 400

    try:
        send_email(name, email, subject, content)
    except Exception as e:
        print(f"SendGrid error: {e}")
        return jsonify({"msg": "Failed to send email", "error": str(e)}), 500


    contact=Contact(name=name,email=email,subject=subject,content=content)
    db.session.add(contact)
    db.session.commit()


    return jsonify({"msg": "Email sent successfully"}), 200


@contact.route('/<int:contact_id>', methods=["DELETE"])
def delete_contact(contact_id):
    user_id, role = get_current_user(request)
    if not user_id:
        return jsonify({"msg": "Invalid or missing token"}), 401
    if role not in ("admin","superadmin"):
        return jsonify({"msg": "Forbidden"}), 403

    target = Contact.query.get_or_404(contact_id)
    db.session.delete(target)
    db.session.commit()
    return jsonify({"msg": "Contact deleted"}), 200




