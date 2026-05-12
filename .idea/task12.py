# Task 12: Email Validation with Regular Expressions

import re

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

# Demonstration with test cases
test_emails = [
    "test@gmail.com",
    "hello@com",
    "user.name@domain.co.uk",
    "invalid-email",
    "missing@domain",
    "user@.com",
    "name@domain.c"
]

print("Email Validation Results:")
print("-" * 30)
for email in test_emails:
    result = is_valid_email(email)
    print(f"is_valid_email('{email}') -> {result}")

# Interactive test
print("\n--- Interactive Test ---")
user_email = input("Enter an email address to validate: ")
if is_valid_email(user_email):
    print(f"'{user_email}' is a VALID email address")
else:
    print(f"'{user_email}' is an INVALID email address")