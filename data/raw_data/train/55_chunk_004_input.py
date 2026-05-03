from typing import List


def detect_junk_emails(smtp_data: dict, trusted_ips: List[str]) -> List[int]:
    """Return session ids where the client IP is not included in the trusted IP list."""
    junk_sessions = []

    for session_id, session_info in smtp_data.items():
        client_ip = session_info.get("client_ip")
        if client_ip is not None and client_ip not in trusted_ips:
            junk_sessions.append(int(session_id))

    return junk_sessions
