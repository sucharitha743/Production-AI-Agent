
import os
import smtplib
from email.message import EmailMessage
import json
import hashlib


def is_duplicate_alert(incident_data):

    critical_logs = incident_data.get("critical_logs", [])

    # Create a unique fingerprint for this incident
    incident_text = "|".join(sorted(critical_logs))
    fingerprint = hashlib.sha256(
        incident_text.encode("utf-8")
    ).hexdigest()

    alert_file = "reports/last_alert.json"

    # Read previous alert fingerprint
    try:
        with open(alert_file, "r") as file:
            previous_alert = json.load(file)
    except FileNotFoundError:
        previous_alert = {}

    # Check whether this incident was already alerted
    if previous_alert.get("fingerprint") == fingerprint:
        print("Duplicate P1 alert detected. Email skipped.")
        return True

    return False


def send_email_alert(incident_data):

    # Send alerts only for P1 incidents
    if incident_data.get("priority") != "P1":
        print("Email alert skipped: Not a P1 incident")
        return
    if is_duplicate_alert(incident_data):
        return

    sender_email = os.getenv("SMTP_EMAIL")
    sender_password = os.getenv("SMTP_PASSWORD")
    receiver_email = os.getenv("ALERT_RECEIVER")

    if not sender_email or not sender_password or not receiver_email:
        print("Email configuration missing. Alert not sent.")
        return

    # Prepare email
    message = EmailMessage()

    message["Subject"] = "CRITICAL: P1 Production Incident Alert"
    message["From"] = sender_email
    message["To"] = receiver_email

    message.set_content(f"""
PRODUCTION INCIDENT ALERT

Incident Status: {incident_data.get("incident_status")}
Priority: {incident_data.get("priority")}
Severity: {incident_data.get("severity")}

Most Affected Service:
{incident_data.get("most_affected_service")}

Probable Root Causes:
{chr(10).join(incident_data.get("root_causes", []))}

Recommended Actions:
{chr(10).join(incident_data.get("recommended_actions", []))}

Please investigate immediately.
""")

    # Send email
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(message)

        print("P1 EMAIL ALERT SENT SUCCESSFULLY!")
        critical_logs = incident_data.get("critical_logs", [])
        incident_text = "|".join(sorted(critical_logs))

        fingerprint = hashlib.sha256(
            incident_text.encode("utf-8")
        ).hexdigest()

        with open("reports/last_alert.json", "w") as file:
            json.dump({"fingerprint": fingerprint}, file, indent=4)

    except Exception as error:
        print("EMAIL ALERT FAILED:", error)
