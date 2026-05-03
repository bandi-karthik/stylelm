from typing import Dict
import re


def extract_session_lines(log_text: str, session_id: str, preserve_case_text: str) -> tuple[str, str]:
    lowercase_lines = "\n".join(
        re.findall(rf".*\[session {session_id}\].*", log_text.lower())
    )
    original_lines = "\n".join(
        re.findall(rf".*\[Session {session_id}\].*", preserve_case_text)
    )
    return lowercase_lines, original_lines


def first_or_none(values):
    return values[0] if values else None


def last_or_none(values):
    return values[-1] if values else None


def parse_session(log_text: str, original_text: str, session_id: str) -> dict:
    session_text, session_text_original = extract_session_lines(log_text, session_id, original_text)

    response_codes = re.findall(r": (\d{3})\s", session_text)
    subjects = re.findall(r"Subject: (.*)", session_text_original)
    client_ips = re.findall(r"hello \[([0-9.]+)\]", session_text)
    senders = re.findall(r"mail from:<([^>]+)>", session_text)
    recipients = re.findall(r"rcpt to:<([^>]+)>", session_text)

    return {
        "status": last_or_none(response_codes),
        "from": first_or_none(senders),
        "to": first_or_none(recipients),
        "subject": first_or_none(subjects).rstrip() if subjects else None,
        "client_ip": first_or_none(client_ips),
    }


def distill_log(log_file_path: str) -> Dict[int, dict]:
    with open(log_file_path, "r") as log_file:
        original_log = log_file.read()

    lower_log = original_log.lower()
    session_ids = sorted(set(re.findall(r"\[session (\d+)\]", lower_log)))

    distilled_sessions = {}
    for session_id in session_ids:
        distilled_sessions[session_id] = parse_session(lower_log, original_log, session_id)

    return distilled_sessions
