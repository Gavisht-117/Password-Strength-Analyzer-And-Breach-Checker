import requests

import main


def test_main_reports_strength_and_breach_count(monkeypatch, capsys):
    monkeypatch.setattr(main, "getpass", lambda prompt: "disposable-test-password")
    monkeypatch.setattr(
        main.strength,
        "check_strength",
        lambda password: {
            "score": 3,
            "label": "Strong",
            "warning": "",
            "suggestions": [],
        },
    )
    monkeypatch.setattr(main.checker, "check_breach", lambda password: 42)

    main.main()

    output = capsys.readouterr().out
    assert "Estimated strength: Strong (3/4)" in output
    assert "PWNED! Found 42 times in breaches" in output


def test_main_handles_network_failure(monkeypatch, capsys):
    monkeypatch.setattr(main, "getpass", lambda prompt: "disposable-test-password")
    monkeypatch.setattr(
        main.strength,
        "check_strength",
        lambda password: {
            "score": 3,
            "label": "Strong",
            "warning": "",
            "suggestions": [],
        },
    )

    def fail_breach_check(password):
        raise requests.Timeout("simulated timeout")

    monkeypatch.setattr(main.checker, "check_breach", fail_breach_check)

    main.main()

    assert "Breach check unavailable" in capsys.readouterr().out
