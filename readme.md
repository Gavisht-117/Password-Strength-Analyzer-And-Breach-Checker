## Password Strength Analyzer & Breach Checker

## What does it do?
This project analyzes the strength of your password and gives a score from 0 to 4.
It provides warnings and suggestions and checks whether the password has appeared in known data breaches.

## How does it work?
The password is hashed locally using SHA-1. Only the first five characters of the resulting hash are sent to the Have I Been Pwned Pwned Passwords API.
The API returns possible matching hash suffixes, and the remaining comparison happens locally.
The full password and complete hash never leave the device.

## How to run

Python 3.10 or newer is required.

One-time setup:

```bash
python -m venv .venv
.venv/bin/python -m pip install -e .
```

Run the application:

```bash
.venv/bin/python main.py
```

If the required dependencies are already installed globally, you can simply run:

```bash
python main.py
```


## How is the strength analyzed?
The project uses zxcvbn to estimate password guessability. It detects common passwords, dictionary words, repeated characters, dates, sequences, and keyboard patterns, then provides a score, warning, and suggestions.


## What I learned through this project?
I learned how API calls work, along with k-anonymity and the role of SHA-1 in the HIBP API.

## Why is SHA-1 used?

SHA-1 is used only because the Have I Been Pwned Pwned Passwords API indexes passwords using SHA-1 hashes. The password is hashed locally, and only the first five characters of the hash are sent to HIBP.
The API returns possible matching hash suffixes, and the complete comparison happens locally.
The full password and complete hash never leave the device. SHA-1 is not being used to securely store passwords and should not be used for that purpose. A real authentication system should store passwords using a dedicated password-hashing algorithm such as Argon2id, scrypt, or bcrypt with a unique salt.

## Technologies used
Python 3, Have I Been Pwned API, Requests, zxcvbn, and pytest.
