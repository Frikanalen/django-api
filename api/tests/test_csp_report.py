import json
import logging

import pytest
from django.test import Client
from django.urls import reverse

URL = reverse("api-csp-report")


@pytest.fixture
def client():
    return Client(enforce_csrf_checks=True)


def logged(caplog):
    return [
        json.loads(r.getMessage().removeprefix("csp-violation "))
        for r in caplog.records
        if r.name == "csp"
    ]


def test_report_uri_format_is_logged_without_query_strings(client, caplog):
    caplog.set_level(logging.WARNING, logger="csp")
    body = {
        "csp-report": {
            "document-uri": "https://frikanalen.tv/reset?token=secret#x",
            "referrer": "",
            "violated-directive": "script-src-elem",
            "effective-directive": "script-src-elem",
            "original-policy": "default-src 'self'",
            "disposition": "report",
            "blocked-uri": "https://evil.example/x.js?k=1",
            "line-number": 3,
            "status-code": 200,
        }
    }
    response = client.post(
        URL, json.dumps(body), content_type="application/csp-report", HTTP_USER_AGENT="Firefox"
    )
    assert response.status_code == 204
    [violation] = logged(caplog)
    assert violation == {
        "document-uri": "https://frikanalen.tv/reset",
        "effective-directive": "script-src-elem",
        "disposition": "report",
        "blocked-uri": "https://evil.example/x.js",
        "line-number": 3,
        "status-code": 200,
        "user-agent": "Firefox",
    }


def test_reporting_api_batch_is_logged(client, caplog):
    caplog.set_level(logging.WARNING, logger="csp")
    body = [
        {
            "type": "csp-violation",
            "body": {
                "documentURL": "https://frikanalen.tv/",
                "effectiveDirective": "img-src",
                "blockedURL": "inline",
                "disposition": "report",
            },
        },
        {"type": "deprecation", "body": {"id": "x"}},
    ]
    response = client.post(URL, json.dumps(body), content_type="application/reports+json")
    assert response.status_code == 204
    [violation] = logged(caplog)
    assert violation["effective-directive"] == "img-src"
    assert violation["blocked-uri"] == "inline"


def test_rejects_garbage_and_oversized_bodies(client):
    assert client.post(URL, "not json", content_type="application/csp-report").status_code == 400
    big = json.dumps({"csp-report": {"document-uri": "x" * 40000}})
    assert client.post(URL, big, content_type="application/csp-report").status_code == 413
    assert client.get(URL).status_code == 405
