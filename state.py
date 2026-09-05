from __future__ import annotations

import os
import re
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

from nicegui import app

from districts import STATS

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
    _migrate_legacy_citizen_records()
    return general["citizens"]


def _applications() -> Dict[str, Dict]:
    general = app.storage.general
    if "citizenship_applications" not in general:
        general["citizenship_applications"] = {}
    _migrate_legacy_citizen_records()
    return general["citizenship_applications"]


def _migrate_legacy_citizen_records() -> None:
    general = app.storage.general
    citizens = general.setdefault("citizens", {})
    applications = general.setdefault("citizenship_applications", {})
    for username, record in list(citizens.items()):
        status = record.get("status", "approved")
        if status == "approved":
            record.pop("status", None)
            continue
        applications.setdefault(username, record)
        del citizens[username]


def _notifications() -> List[Dict]:
    general = app.storage.general
    if "president_notifications" not in general:
        legacy = general.pop("admin_notifications", None)
        general["president_notifications"] = legacy if legacy is not None else []
    return general["president_notifications"]


def normalize_username(username: str) -> str:
    return username.strip().lower()


def _president_record() -> Dict:
    general = app.storage.general
    president = general.get("president")
    if not president:
        president = {
            "name": os.environ.get(
                "CYBERPOLIS_PRESIDENT_NAME", "CyberthonHunter66HackerChatGPT"
            ),
            "username": normalize_username(
                os.environ.get("CYBERPOLIS_PRESIDENT_USERNAME", "adminowner")
            ),
            "password": os.environ.get("CYBERPOLIS_PRESIDENT_PASSWORD", "MayaVasu@1"),
        }
        general["president"] = president
    president.setdefault(
        "name",
        os.environ.get("CYBERPOLIS_PRESIDENT_NAME", "CyberthonHunter66HackerChatGPT"),
    )
    president.setdefault(
        "username",
        normalize_username(os.environ.get("CYBERPOLIS_PRESIDENT_USERNAME", "adminowner")),
    )
    president.setdefault("password", os.environ.get("CYBERPOLIS_PRESIDENT_PASSWORD", "MayaVasu@1"))
    return president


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


def is_president() -> bool:
    return bool(app.storage.user.get("is_president"))


def is_logged_in() -> bool:
    if is_president():
        return True
    username = app.storage.user.get("citizen_username")
    if not username:
        username = app.storage.user.get("citizen_email")
    if not username:
        return False
    citizen = _citizens().get(normalize_username(username))
    return citizen is not None


def current_citizen_username() -> Optional[str]:
    username = app.storage.user.get("citizen_username") or app.storage.user.get("citizen_email")
    return normalize_username(username) if username else None


def current_citizen_name() -> Optional[str]:
    username = current_citizen_username()
    if not username:
        return None
    citizen = _citizens().get(username)
    return citizen.get("name") if citizen else None


def current_display_name() -> Optional[str]:
    if is_president():
        return _president_record().get("name")
    return current_citizen_name()


def pending_citizens() -> List[Dict]:
    rows = []
    for username, application in _applications().items():
        if application.get("status") == "pending":
            rows.append(
                {
                    "username": username,
                    "name": application.get("name", ""),
                    "requested_at": application.get("requested_at", ""),
                }
            )
    rows.sort(key=lambda row: row.get("requested_at", ""), reverse=True)
    return rows


def unread_president_notifications() -> List[Dict]:
    return [n for n in _notifications() if not n.get("read")]


def mark_notifications_read() -> None:
    for note in _notifications():
        note["read"] = True


def _notify_president_signup(name: str, username: str) -> None:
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
        f"\n[TECHNOPOLIS] NEW SIGNUP REQUEST — {name} (@{username})\n"
        f"Review at /president/console  (pending approvals)\n"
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
    if key == _president_record().get("username"):
        return "That username is reserved for the President."

    citizens = _citizens()
    applications = _applications()
    if key in citizens:
        return "That username is taken. Try another."

    existing = applications.get(key)
    if existing:
        if existing.get("status") == "pending":
            return "This username is already awaiting presidential approval."
        if existing.get("status") == "rejected":
            return "This application was declined. Contact the President if you believe that is an error."
        return "That username is taken. Try another."

    applications[key] = {
        "name": name,
        "username": key,
        "password": password,
        "status": "pending",
        "requested_at": datetime.now(timezone.utc).isoformat(),
    }
    _notify_president_signup(name, key)
    return ""


def login_citizen(username: str, password: str) -> str:
    raw = username.strip()
    if not raw or not password:
        return "Enter your username and password."
    key = normalize_username(raw)
    citizen = _citizens().get(key)
    if citizen is not None:
        if citizen.get("password") != password:
            return "Username or password does not match our records."
        app.storage.user.pop("is_president", None)
        app.storage.user.pop("president_username", None)
        app.storage.user["citizen_username"] = key
        app.storage.user.pop("citizen_email", None)
        ensure_state()
        return ""

    application = _applications().get(key)
    if application is None or application.get("password") != password:
        return "Username or password does not match our records."
    if application.get("status") == "pending":
        return "Your citizenship is awaiting presidential approval. You will be able to log in once approved."
    if application.get("status") == "rejected":
        return "This citizenship request was not approved."
    return "Username or password does not match our records."


def login_president(username: str, password: str) -> str:
    raw = username.strip()
    if not raw or not password:
        return "Enter your president credentials."
    president = _president_record()
    key = normalize_username(raw)
    if key != president.get("username") or password != president.get("password"):
        return "President credentials do not match our records."
    app.storage.user.pop("citizen_username", None)
    app.storage.user.pop("citizen_email", None)
    app.storage.user["is_president"] = True
    app.storage.user["president_username"] = key
    ensure_state()
    return ""


def login_account(username: str, password: str) -> str:
    raw = username.strip()
    if not raw or not password:
        return "Enter your username and password."
    key = normalize_username(raw)
    if key == _president_record().get("username"):
        return login_president(username, password)
    return login_citizen(username, password)


def logout_citizen() -> None:
    app.storage.user.pop("citizen_username", None)
    app.storage.user.pop("citizen_email", None)


def logout_president() -> None:
    app.storage.user.pop("is_president", None)
    app.storage.user.pop("president_username", None)


def logout_session() -> None:
    logout_citizen()
    logout_president()


def approve_citizen(username: str) -> str:
    key = normalize_username(username)
    applications = _applications()
    application = applications.get(key)
    if not application or application.get("status") != "pending":
        return "Application not found."
    citizens = _citizens()
    citizens[key] = {
        "name": application.get("name", ""),
        "username": key,
        "password": application["password"],
        "approved_at": datetime.now(timezone.utc).isoformat(),
    }
    del applications[key]
    return ""


def reject_citizen(username: str) -> str:
    applications = _applications()
    application = applications.get(normalize_username(username))
    if not application or application.get("status") != "pending":
        return "Application not found."
    application["status"] = "rejected"
    application["reviewed_at"] = datetime.now(timezone.utc).isoformat()
    return ""
