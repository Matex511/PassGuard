# PassGuard - Password Strength Checker

## About
PassGuard is a beginner-friendly Python command-line
tool that evaluates password strength.

It checks:
- Password length
- Lowercase letters
- Uppercase letters
- Numbers
- Special symbols

## Features
- Rates passwords as Weak, Medium or Strong.
- Gives tips for improving weak passwords.
- Uses Python getpass to hide password input.
- Does not store or print passwords.

## Requirements
- Python 3

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run:

python3 passguard.py

## Week 2
- Estimates password entropy in bits
- Flags common words, sequences, repeats and years
- Run test: pytest -v (needs pytest)

## Week 3
## Breach check (k-anonymity)

## Checking if a Password Has Been Leaked

This week, I worked on adding a new feature to my PassGuard project. The idea was to make it possible for users to check whether their passwords have appeared in any known data breaches.

For this, I used the Have I Been Pwned API.

One thing I was concerned about was privacy. I didn't want users' actual passwords being sent over the internet just to check if they had been exposed. So, I researched k-anonymity and used it to handle the password check more safely.

Here is how I implemented it:

1. First, PassGuard converts the password into a SHA-1 hash.
2. It takes only the first five characters of the hash and sends them to the API.
3. The API returns a list of hashes that start with those same five characters.
4. PassGuard checks the returned list locally to see if there is a match.

This means the actual password is never sent to Have I Been Pwned. Only part of its hash is shared, which helps protect the user's privacy.

I also added a small error message for situations where there is no internet connection, so the program doesn't just crash when the API cannot be reached.

How to run the project

Install the required packages:

bash:
pip install requests pytest
or use vs code and install it there

Run PassGuard:

bash:
python passguard.py

Run the tests:

bash:
pytest -v

I also made sure the tests can run without an internet connection.

It's a small improvement to PassGuard, but it helped me understand more about password security, API integration and protecting user information when working with external services.

## Developer
Martins Obalaja

Cybersecurity Intern
