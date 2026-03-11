import smtplib
from email.mime.text import MIMEText
from app.config import settings


def send_alert_email(to_email: str, url: str, message: str) -> None:
    subject = f"[Sentinel Alert] {url} is DOWN"
    body = (
        f"Sentinel has detected that the following URL is DOWN:\n\n"
        f"  URL     : {url}\n"
        f"  Details : {message}\n\n"
        f"Please check your server immediately."
    )
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = settings.EMAIL_FROM
    msg["To"] = to_email

    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
            server.send_message(msg)
    except Exception as exc:
        print(f"[email_utils] Failed to send alert email: {exc}")