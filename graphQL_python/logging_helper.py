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
