"""Allow-list validation. This is the security boundary: nothing that fails here reaches the SOAP command."""

import re

# AccountMgr.h: MAX_ACCOUNT_STR 17, MAX_PASS_STR 16. The upper lengths below match those limits exactly.
ACCOUNT_RE = re.compile(r"[A-Za-z0-9]{1,17}")
# No spaces (the console splits arguments on them), no % or braces (format strings), and no XML specials.
PASSWORD_RE = re.compile(r"[A-Za-z0-9!@#$*_.-]{8,16}")

ACCOUNT_RULE = "1 to 17 letters or digits."
PASSWORD_RULE = "8 to 16 characters: letters, digits, or ! @ # $ * _ . - (upper and lower case count as the same), and not your account name."


def validate_account(name: str) -> str | None:
    """Return the normalized (uppercased) name, or None if invalid."""
    if ACCOUNT_RE.fullmatch(name):
        return name.upper()
    return None


def validate_password(password: str, account: str) -> bool:
    """Compare without case, because the server stores both names and passwords in upper case."""
    return PASSWORD_RE.fullmatch(password) is not None and password.upper() != account.upper()
