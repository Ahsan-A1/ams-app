import os
import sys

from dotenv import load_dotenv

load_dotenv()

# UTF-8 on stdout/stderr for foreign languages
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

SKIM_MODEL = "claude-haiku-4-5-20251001"
CHALLENGER_MODEL = "claude-opus-4-8"
HTTP_TIMEOUT_SECONDS = 20
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)


def require_api_key() -> None:
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit("ERROR: ANTHROPIC_API_KEY missing")
