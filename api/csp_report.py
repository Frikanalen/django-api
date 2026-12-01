"""Collects Content-Security-Policy violation reports from browsers.

The frontend's policy names this endpoint in `report-uri` (and, through
the Reporting-Endpoints header, in `report-to`). Browsers post here
whatever the policy blocked, or would have blocked while it is
report-only. Each violation becomes one log line on the "csp" logger, so
they end up in Loki next to everything else:

    {namespace="django"} |= "csp-violation"

Nothing is stored in the database. Anyone can post here, so the body is
capped, and URLs lose their query strings and fragments before they are
logged: a password-reset or invitation link must not land in the logs.
"""

import json
import logging
from typing import Any
from urllib.parse import urlsplit, urlunsplit

from django.http import HttpRequest, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

logger = logging.getLogger("csp")

# A real report is well under 2 KB; a batch from the Reporting API holds a
# handful of them.
MAX_BODY_BYTES = 32 * 1024
MAX_REPORTS_PER_REQUEST = 20
MAX_FIELD_CHARS = 300

# Fields worth keeping, in report-uri (kebab-case) spelling. The Reporting
# API sends the same ones in camelCase.
FIELDS = {
    "document-uri": "documentURL",
    "referrer": "referrer",
    "effective-directive": "effectiveDirective",
    "blocked-uri": "blockedURL",
    "source-file": "sourceFile",
    "line-number": "lineNumber",
    "column-number": "columnNumber",
    "disposition": "disposition",
    "script-sample": "sample",
    "status-code": "statusCode",
}
URL_FIELDS = {"document-uri", "referrer", "blocked-uri", "source-file"}


def strip_url(value: str) -> str:
    """Drop query string and fragment; leave keywords like 'inline' alone."""
    try:
        parts = urlsplit(value)
    except ValueError:
        return value[:MAX_FIELD_CHARS]
    if not parts.scheme or not parts.netloc:
        return value[:MAX_FIELD_CHARS]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))[:MAX_FIELD_CHARS]


def normalise(report: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for kebab, camel in FIELDS.items():
        value = report.get(kebab, report.get(camel))
        if value is None or value == "":
            continue
        if isinstance(value, str):
            value = strip_url(value) if kebab in URL_FIELDS else value[:MAX_FIELD_CHARS]
        elif not isinstance(value, int):
            continue
        out[kebab] = value
    return out


def extract_reports(payload: Any) -> list[dict[str, Any]]:
    # report-uri: {"csp-report": {...}}
    if isinstance(payload, dict) and isinstance(payload.get("csp-report"), dict):
        return [payload["csp-report"]]
    # report-to (Reporting API): [{"type": "csp-violation", "body": {...}}, ...]
    if isinstance(payload, list):
        return [
            item["body"]
            for item in payload[:MAX_REPORTS_PER_REQUEST]
            if isinstance(item, dict)
            and item.get("type") == "csp-violation"
            and isinstance(item.get("body"), dict)
        ]
    return []


@csrf_exempt
@require_POST
def report(request: HttpRequest) -> HttpResponse:
    """Log CSP violation reports. Always answers 204 to a well-formed post."""
    length = int(request.headers.get("Content-Length") or 0)
    if length > MAX_BODY_BYTES:
        return HttpResponse(status=413)
    body = request.read(MAX_BODY_BYTES + 1)
    if len(body) > MAX_BODY_BYTES:
        return HttpResponse(status=413)
    try:
        payload = json.loads(body)
    except ValueError:
        return HttpResponse(status=400)

    user_agent = request.headers.get("User-Agent", "")[:MAX_FIELD_CHARS]
    for raw in extract_reports(payload):
        violation = normalise(raw)
        if violation:
            violation["user-agent"] = user_agent
            logger.warning("csp-violation %s", json.dumps(violation, sort_keys=True))
    return HttpResponse(status=204)
