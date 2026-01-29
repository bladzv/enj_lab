"""Logging helper: append structured ISO 8601 error entries to `logs.txt`.
"""

import os
import traceback
from datetime import datetime, timezone


def _logs_path():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    return os.path.join(repo_root, 'logs.txt')


def _iso_now():
    return datetime.now(timezone.utc).isoformat()


def log_error(message, exc=None, context=None):
    """Append a structured error entry to logs.txt.

    message: short description
    exc: exception instance or string
    context: optional dict with minimal context (avoid secrets)
    """
    parts = [f"{_iso_now()} ERROR: {message}"]
    if exc is not None:
        if isinstance(exc, BaseException):
            parts.append('Exception:')
            parts.append(''.join(traceback.format_exception(type(exc), exc, exc.__traceback__)))
        else:
            parts.append(f'Exception: {str(exc)}')
    if context:
        try:
            parts.append(f'Context: {repr(context)}')
        except Exception:
            parts.append('Context: <unrepresentable>')

    entry = '\n'.join(parts) + '\n\n'
    try:
        with open(_logs_path(), 'a', encoding='utf-8') as f:
            f.write(entry)
    except Exception:
        # Best-effort: do not raise from logger
        pass


def pretty_print_response(resp):
    """Convenience helper: pretty-print a requests.Response or JSON-like object.

    Tries to decode JSON and prints a formatted representation. If decoding
    fails, prints raw text. Returns the printed object for convenience.
    """
    import json

    obj = None
    # Accept either requests.Response or a raw dict/list
    try:
        # If resp has .json(), prefer that
        if hasattr(resp, 'json') and callable(resp.json):
            obj = resp.json()
        else:
            obj = resp
    except Exception:
        # Fall back to text if JSON decoding fails
        try:
            text = resp.text if hasattr(resp, 'text') else str(resp)
            print(text)
            return text
        except Exception:
            print(repr(resp))
            return resp

    try:
        pretty = json.dumps(obj, indent=2, ensure_ascii=False)
        print(pretty)
        return obj
    except Exception:
        # If serialization fails, fall back to repr
        print(repr(obj))
        return obj
