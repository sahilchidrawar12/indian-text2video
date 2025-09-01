#!/usr/bin/env python3
import os, smtplib, requests
from email.message import EmailMessage
SLACK=os.environ.get("SLACK_WEBHOOK")
SMTP_HOST=os.environ.get("SMTP_HOST")
SMTP_PORT=int(os.environ.get("SMTP_PORT","587"))
SMTP_USER=os.environ.get("SMTP_USER")
SMTP_PASS=os.environ.get("SMTP_PASS")
SENDGRID=os.environ.get("SENDGRID_API_KEY")
TO_EMAIL="sahilchidrawar@gmail.com"

def slack(msg):
    if not SLACK: return
    requests.post(SLACK, json={"text":msg})

def email(subject, body, to=TO_EMAIL):
    if SENDGRID:
        # send via sendgrid
        url="https://api.sendgrid.com/v3/mail/send"
        headers={"Authorization":f"Bearer {SENDGRID}","Content-Type":"application/json"}
        data={
            "personalizations":[{"to":[{"email":to}]}],
            "from":{"email":SMTP_USER or "noreply@local"},
            "subject":subject,
            "content":[{"type":"text/plain","value":body}]
        }
        requests.post(url, headers=headers, json=data)
        return
    if not SMTP_HOST: return
    msg=EmailMessage()
    msg["From"]=SMTP_USER
    msg["To"]=to
    msg["Subject"]=subject
    msg.set_content(body)
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as s:
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
