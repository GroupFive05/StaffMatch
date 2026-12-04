import os
import smtplib
import ssl
from email.message import EmailMessage


def _settings() -> dict:
    return {
        "host": os.getenv("SMTP_HOST", "").strip(),
        "port": int(os.getenv("SMTP_PORT", "587") or 587),
        "user": os.getenv("SMTP_USER", "").strip(),
        "password": os.getenv("SMTP_PASSWORD", ""),
        "sender": os.getenv("SMTP_FROM", "").strip(),
        "starttls": os.getenv("SMTP_STARTTLS", "true").strip().lower() not in ("0", "false", "no"),
    }


def _smtp_configured() -> bool:
    cfg = _settings()
    return bool(cfg["host"] and (cfg["sender"] or cfg["user"]))


def channel():
    """'ans' (SAP Alert Notification) se ANS_ACCESS_EVENT_TYPE è impostato, 'smtp' se configurato, altrimenti None."""
    if os.getenv("ANS_ACCESS_EVENT_TYPE", "").strip():
        return "ans"
    return "smtp" if _smtp_configured() else None


def is_configured() -> bool:
    return channel() is not None


def send_mail(to: str, subject: str, body: str) -> None:
    """Invio SMTP al solo destinatario indicato. Configurazione via SMTP_* (vedi _settings)."""
    cfg = _settings()
    if not _smtp_configured():
        raise RuntimeError("SMTP non configurato")

    message = EmailMessage()
    message["From"] = cfg["sender"] or cfg["user"]
    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    with smtplib.SMTP(cfg["host"], cfg["port"], timeout=20) as server:
        if cfg["starttls"]:
            server.starttls(context=ssl.create_default_context())
        if cfg["user"]:
            server.login(cfg["user"], cfg["password"])
        server.send_message(message)


def access_credentials_mail(nome, email, role, password, app_url, admin_name, reset=False) -> dict:
    subject = (
        "MIRA – D&A Advisory Cockpit: your password has been reset"
        if reset else "MIRA – D&A Advisory Cockpit: your access credentials"
    )
    intro = (
        "your password for MIRA – D&A Advisory Cockpit has been reset."
        if reset else
        f"you have been granted access to MIRA – D&A Advisory Cockpit with the role {role}."
    )
    link = app_url if str(app_url or "").startswith(("http://", "https://")) else ""
    lines = [f"Hi {nome},", "", intro, ""]
    if link:
        lines.append(f"Link: {link}")
    lines += [
        f"User ID: {email}",
        f"Temporary password: {password}",
        "",
        "At your first sign-in you will be asked to choose a new password "
        "(it must be different from the temporary one and from the default password).",
        "",
        "Best regards,",
        admin_name or "MIRA Administrator",
    ]
    return {"to": email, "subject": subject, "body": "\n".join(lines)}


def deliver_access_mail(mail: dict, send: bool) -> dict:
    """Invia la mail se richiesto e configurato; restituisce l'esito, sempre con la bozza."""
    via = channel()
    result = {
        "mail": mail, "email_sent": False, "email_configured": via is not None,
        "email_channel": via, "email_error": None,
    }
    if send and via:
        try:
            if via == "ans":
                from . import notification_service
                notification_service.send_access_credentials(mail["to"], mail["subject"], mail["body"])
            else:
                send_mail(mail["to"], mail["subject"], mail["body"])
            result["email_sent"] = True
        except Exception as exc:
            result["email_error"] = f"{type(exc).__name__}: {exc}"
    return result
