from zxcvbn import zxcvbn


STRENGTH_LABELS = ("Very weak", "Weak", "Average", "Strong", "Very strong")


def check_strength(password):
    """Estimate password guessability and return concise user feedback."""
    if not password:
        return {
            "score": 0,
            "label": "Very weak",
            "warning": "Password cannot be empty.",
            "suggestions": ["Enter a password or passphrase."],
        }

    result = zxcvbn(password)
    score = result["score"]

    return {
        "score": score,
        "label": STRENGTH_LABELS[score],
        "warning": result["feedback"]["warning"],
        "suggestions": result["feedback"]["suggestions"],
    }
