from __future__ import annotations

import os
import re
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

from nicegui import app

from districts import STATS

ADMIN_PASSWORD = os.environ.get("CYBERPOLIS_ADMIN_PASSWORD", "cyberpolis-founders")

USERNAME_RE = re.compile(r"^[a-zA-Z0-9_]{3,20}$")
PASSWORD_SPECIAL_RE = re.compile(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?`~]")

PASSWORD_REQUIREMENTS = (
    "Password must be at least 8 characters and include uppercase, "
    "lowercase, a number, and a special character."
)


def ensure_state() -> Dict:
    state = app.storage.user
    if "stats" not in state:
        state["stats"] = {key: 0 for key in STATS}
    else:
        for key in STATS:
            state["stats"].setdefault(key, 0)
    if "completed" not in state:
        state["completed"] = {}
    return state


def get_choice(district_id: str, activity_id: str):
    state = ensure_state()
    return state["completed"].get(district_id, {}).get(activity_id)


def apply_choice(district_id: str, activity_id: str, choice_id: str, delta: Dict[str, int]) -> Dict:
    state = ensure_state()
    if get_choice(district_id, activity_id):
        return state

    district_map = state["completed"].setdefault(district_id, {})
    district_map[activity_id] = choice_id

    for key, amount in delta.items():
        state["stats"][key] = max(0, int(state["stats"].get(key, 0)) + int(amount))

    return state


def visited_count() -> int:
    state = ensure_state()
    return len(state["completed"])


def _citizens() -> Dict[str, Dict]:
    general = app.storage.general
    if "citizens" not in general:
        general["citizens"] = {}
    for citizen in general["citizens"].values():
        citizen.setdefault("status", "approved")
    return general["citizens"]


def _notifications() -> List[Dict]:
    general = app.storage.general
    if "admin_notifications" not in general:
        general["admin_notifications"] = []
    return general["admin_notifications"]


def normalize_username(username: str) -> str:
    return username.strip().lower()


def _founder_usernames() -> set[str]:
    return {
        normalize_username(name)
        for name in os.environ.get("CYBERPOLIS_FOUNDER_USERNAMES", "adminowner1").split(",")
        if name.strip()
    }


def _is_founder_username(username: str) -> bool:
    return normalize_username(username) in _founder_usernames()


def _citizen_is_founder(citizen: Optional[Dict]) -> bool:
    if not citizen:
        return False
    if citizen.get("role") == "founder":
        return True
    username = citizen.get("username", "")
    return _is_founder_username(username)


def validate_username(username: str) -> str:
    username = username.strip()
    if not username:
        return "Choose a username."
    if " " in username:
        return "Username cannot contain spaces."
    if not USERNAME_RE.match(username):
        return "Username must be 3–20 characters: letters, numbers, or underscores only."
    return ""


def validate_password(password: str) -> str:
    if len(password) < 8:
        return "Password must be at least 8 characters."
    if not re.search(r"[A-Z]", password):
        return "Password must include at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return "Password must include at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return "Password must include at least one number."
    if not PASSWORD_SPECIAL_RE.search(password):
        return "Password must include at least one special character (!@#$%^&* etc.)."
    return ""


def password_checklist(password: str) -> List[Tuple[str, bool]]:
    return [
        ("At least 8 characters", len(password) >= 8),
        ("One uppercase letter", bool(re.search(r"[A-Z]", password))),
        ("One lowercase letter", bool(re.search(r"[a-z]", password))),
        ("One number", bool(re.search(r"[0-9]", password))),
        ("One special character", bool(PASSWORD_SPECIAL_RE.search(password))),
    ]


def is_logged_in() -> bool:
    username = app.storage.user.get("citizen_username")
    if not username:
        # Legacy session key
        username = app.storage.user.get("citizen_email")
    if not username:
        return False
    citizen = _citizens().get(normalize_username(username))
    return bool(citizen and citizen.get("status") == "approved")


def is_admin() -> bool:
    return bool(app.storage.user.get("is_admin"))


def is_founder() -> bool:
    username = app.storage.user.get("citizen_username") or app.storage.user.get("citizen_email")
    if not username:
        return False
    citizen = _citizens().get(normalize_username(username))
    return _citizen_is_founder(citizen)


def current_citizen_username() -> Optional[str]:
    username = app.storage.user.get("citizen_username") or app.storage.user.get("citizen_email")
    return normalize_username(username) if username else None


def current_citizen_name() -> Optional[str]:
    username = current_citizen_username()
    if not username:
        return None
    citizen = _citizens().get(username)
    return citizen.get("name") if citizen else None


def pending_citizens() -> List[Dict]:
    rows = []
    for username, citizen in _citizens().items():
        if citizen.get("status") == "pending":
            rows.append(
                {
                    "username": username,
                    "name": citizen.get("name", ""),
                    "requested_at": citizen.get("requested_at", ""),
                }
            )
    rows.sort(key=lambda row: row.get("requested_at", ""), reverse=True)
    return rows


def unread_admin_notifications() -> List[Dict]:
    return [n for n in _notifications() if not n.get("read")]


def mark_notifications_read() -> None:
    for note in _notifications():
        note["read"] = True


def _notify_admin_signup(name: str, username: str) -> None:
    note = {
        "id": str(uuid.uuid4()),
        "type": "signup",
        "name": name,
        "username": username,
        "at": datetime.now(timezone.utc).isoformat(),
        "read": False,
        "message": f"New citizenship request from {name} (@{username})",
    }
    notes = _notifications()
    notes.insert(0, note)
    del notes[100:]
    print(
        f"\n[CYBERPOLIS] NEW SIGNUP REQUEST — {name} (@{username})\n"
        f"Review at /admin  (pending approvals)\n"
    )


def signup_citizen(name: str, username: str, password: str, confirm: str) -> str:
    name = name.strip()
    raw_username = username.strip()
    if not name or not raw_username or not password:
        return "Fill in every field to become a citizen."

    username_error = validate_username(raw_username)
    if username_error:
        return username_error

    password_error = validate_password(password)
    if password_error:
        return password_error

    if password != confirm:
        return "Passwords do not match."

    key = normalize_username(raw_username)
    citizens = _citizens()
    existing = citizens.get(key)
    founder = _is_founder_username(key)
    if existing and not (founder and existing.get("status") in ("pending", "rejected")):
        if existing.get("status") == "pending":
            return "This username is already awaiting founder approval."
        if existing.get("status") == "rejected":
            return "This application was declined. Contact the founders if you believe that is an error."
        return "That username is taken. Try another."

    citizens[key] = {
        "name": name,
        "username": key,
        "password": password,
        "status": "approved" if founder else "pending",
        "role": "founder" if founder else "citizen",
        "requested_at": datetime.now(timezone.utc).isoformat(),
    }
    if founder:
        citizens[key]["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    else:
        _notify_admin_signup(name, key)
    return ""


def login_citizen(username: str, password: str) -> str:
    raw = username.strip()
    if not raw or not password:
        return "Enter your username and password."
    key = normalize_username(raw)
    citizen = _citizens().get(key)
    if citizen is None or citizen.get("password") != password:
        return "Username or password does not match our records."
    status = citizen.get("status", "approved")
    founder = _citizen_is_founder(citizen)
    if founder:
        citizen["status"] = "approved"
        citizen["role"] = "founder"
        citizen["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    elif status == "pending":
        return "Your citizenship is awaiting founder approval. You will be able to log in once approved."
    elif status == "rejected":
        return "This citizenship request was not approved."
    app.storage.user["citizen_username"] = key
    app.storage.user.pop("citizen_email", None)
    if founder:
        app.storage.user["is_admin"] = True
    ensure_state()
    return ""


def logout_citizen() -> None:
    app.storage.user.pop("citizen_username", None)
    app.storage.user.pop("citizen_email", None)
    app.storage.user.pop("is_admin", None)


def login_admin(password: str) -> str:
    if password != ADMIN_PASSWORD:
        return "Founder access denied."
    app.storage.user["is_admin"] = True
    return ""


def logout_admin() -> None:
    app.storage.user.pop("is_admin", None)


def approve_citizen(username: str) -> str:
    citizens = _citizens()
    citizen = citizens.get(normalize_username(username))
    if not citizen:
        return "Citizen not found."
    citizen["status"] = "approved"
    citizen["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    return ""


def reject_citizen(username: str) -> str:
    citizens = _citizens()
    citizen = citizens.get(normalize_username(username))
    if not citizen:
        return "Citizen not found."
    citizen["status"] = "rejected"
    citizen["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    return ""
