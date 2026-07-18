import hashlib

import checker


class FakeResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        """Remain compatible when HTTP status checking is added."""


def test_reports_matching_breached_password(monkeypatch):
    password = "disposable-test-password"
    password_hash = hashlib.sha1(password.encode()).hexdigest().upper()

    def fake_get(url, **kwargs):
        assert url.endswith(password_hash[:5])
        assert kwargs["headers"]["Add-Padding"] == "true"
        assert kwargs["timeout"] == checker.REQUEST_TIMEOUT_SECONDS
        return FakeResponse(f"{password_hash[5:]}:42")

    monkeypatch.setattr(checker.requests, "get", fake_get)

    assert checker.check_breach(password) == 42


def test_reports_password_not_found(monkeypatch):
    def fake_get(url, **kwargs):
        return FakeResponse("00000000000000000000000000000000000:7")

    monkeypatch.setattr(checker.requests, "get", fake_get)

    result = checker.check_breach("another-disposable-test-password")

    assert result == 0


def test_ignores_padding_and_malformed_response_lines(monkeypatch):
    def fake_get(url, **kwargs):
        return FakeResponse("malformed\n00000000000000000000000000000000000:0")

    monkeypatch.setattr(checker.requests, "get", fake_get)

    assert checker.check_breach("disposable-test-password") == 0
