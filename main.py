from getpass import getpass

import checker
import requests
import strength


def main():
    password = getpass("Enter your password: ")
    strength_result = strength.check_strength(password)
    print(
        f"Estimated strength: {strength_result['label']} "
        f"({strength_result['score']}/4)"
    )

    if strength_result["warning"]:
        print(f"Warning: {strength_result['warning']}")

    for suggestion in strength_result["suggestions"]:
        print(f"Suggestion: {suggestion}")

    try:
        breach_count = checker.check_breach(password)
    except requests.RequestException:
        print("Breach check unavailable. Check your connection and try again.")
        return

    if breach_count:
        print(f"PWNED! Found {breach_count} times in breaches")
    else:
        print("Good news! Not found in any breaches")


if __name__ == "__main__":
    main()
