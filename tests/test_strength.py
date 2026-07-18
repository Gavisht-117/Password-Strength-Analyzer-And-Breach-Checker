from strength import check_strength


def test_common_password_pattern_is_weak():
    result = check_strength("Password1!")

    assert result["score"] <= 1
    assert result["label"] in {"Very weak", "Weak"}
    assert result["warning"]


def test_long_passphrase_is_strong():
    result = check_strength("correct horse battery staple")

    assert result["score"] == 4
    assert result["label"] == "Very strong"


def test_empty_password_is_very_weak():
    result = check_strength("")

    assert result["score"] == 0
    assert result["label"] == "Very weak"
