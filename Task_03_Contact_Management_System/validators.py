
import re


def validate_name(name):
    if not name or not name.strip():
        return False

    if len(name.strip()) < 2:
        return False

    return bool(re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", name.strip()))


def validate_phone(phone):
    if not phone:
        return False

    cleaned_phone = re.sub(r"[\s()+-]", "", phone)

    return cleaned_phone.isdigit() and 7 <= len(cleaned_phone) <= 15


def validate_email(email):
    if not email or not email.strip():
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(pattern, email.strip()))
