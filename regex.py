import re


def validate_age(age):
    return bool(re.fullmatch(r"(?:[1-9]|[1-9][0-9]|1[01][0-9]|120)", age))



def validate_phone(phone):
    return bool(re.fullmatch(r"[6-9][0-9]{9}", phone))


def validate_date(date):
    return bool(re.fullmatch(r"(0[1-9]|[12][0-9]|3[01])-(0[1-9]|1[0-2])-[0-9]{4}", date))


def extract_hashtags(text):
    return re.findall(r"#\w+", text)

print("=== Age Validation ===")

for age in ["25", "17", "150", "abc", "120"]:
    print(f"{age} -> {validate_age(age)}")


print("\n=== Phone Validation ===")

for phone in ["9876543210", "1234567890", "98765", "8765432109"]:
    print(f"{phone} -> {validate_phone(phone)}")


print("\n=== Date Validation ===")

for date in ["09-12-2026", "31-12-2025", "45-13-2025", "01-01-2024"]:
    print(f"{date} -> {validate_date(date)}")


print("\n=== Hashtag Extraction ===")

text = "Learning #Python and #MachineLearning is fun! #AI"
print(extract_hashtags(text))