"""Settings loaded from .streamlit/secrets.toml, environment variables, or a git-ignored .env file.

secrets.toml wins over the environment when a key is set in both.
"""

import os
from dataclasses import dataclass

import streamlit as st
from dotenv import load_dotenv


# Nothing limits wrong keys, so the key itself has to be too long to guess.
MIN_KEY_LENGTH = 24


@dataclass(frozen=True)
class Config:
    signup_key: str
    soap_url: str
    soap_user: str
    soap_pass: str
    realmlist: str
    debug: bool


def _get(key: str, default: str | None = None) -> str | None:
    try:
        if key in st.secrets:
            return str(st.secrets[key])
    except Exception:  # no secrets.toml present
        pass
    return os.environ.get(key, default)


def load_config() -> Config:
    load_dotenv()
    missing = [k for k in ("TOFU_SIGNUP_KEY", "TOFU_SOAP_USER", "TOFU_SOAP_PASS") if not _get(k)]
    if missing:
        raise RuntimeError(f"Missing required settings: {', '.join(missing)}")
    if len(_get("TOFU_SIGNUP_KEY")) < MIN_KEY_LENGTH:
        raise RuntimeError(f"TOFU_SIGNUP_KEY must have at least {MIN_KEY_LENGTH} characters")
    return Config(
        signup_key=_get("TOFU_SIGNUP_KEY"),
        soap_url=_get("TOFU_SOAP_URL", "http://127.0.0.1:7878/"),
        soap_user=_get("TOFU_SOAP_USER"),
        soap_pass=_get("TOFU_SOAP_PASS"),
        realmlist=_get("TOFU_REALMLIST", ""),
        debug=_get("TOFU_DEBUG", "0") == "1",
    )
