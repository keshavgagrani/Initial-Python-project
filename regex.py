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

# Reading a text file



try:
    
    file = open("data.txt", "r")

    
    content = file.read()

except FileNotFoundError:
    print("Error: File not found!")

except Exception as e:
    print("Error:", e)

else:
    print("File read successfully!")
    print("File Content:")
    print(content)

finally:
    try:
        file.close()
        print("File closed successfully!")
    except NameError:
        print("File was not opened.")


#   Exception Handling in a Banking Application


try:
    balance = 5000

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount > balance:
        raise ValueError("Insufficient balance")

    balance = balance - amount

except ValueError as e:
    print("Error:", e)

else:
    print("Withdrawal successful!")
    print("Remaining balance:", balance)

finally:
    print("Thank you for using our banking service!")


# Creating custom exception

class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance!")

    balance -= amount

except InsufficientBalanceError as e:
    print("Bank Error:", e)

except ValueError:
    print("Please enter a valid amount.")

else:
    print("Withdrawal successful!")
    print("Available balance:", balance)

finally:
    print("Transaction completed.")


# Custom Exceptions

class InsufficientBalanceError(Exception):
    pass

class InvalidAmountError(Exception):
    pass


# Initial Balance
balance = 10000


while True:
    print("\n===== BANKING APPLICATION =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice == 2:
            amount = int(input("Enter deposit amount: "))

            if amount <= 0:
                raise InvalidAmountError(
                    "Deposit amount must be positive!"
                )

            balance += amount
            print("Amount deposited successfully!")
            print("New balance:", balance)

        elif choice == 3:
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                raise InvalidAmountError(
                    "Withdrawal amount must be positive!"
                )

            if amount > balance:
                raise InsufficientBalanceError(
                    "Insufficient account balance!"
                )

            balance -= amount
            print("Withdrawal successful!")
            print("Remaining balance:", balance)

        elif choice == 4:
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")

    except ValueError:
        print("Error: Please enter numbers only.")

    except InvalidAmountError as e:
        print("Invalid Amount:", e)

    except InsufficientBalanceError as e:
        print("Bank Error:", e)

    else:
        print("Transaction processed successfully.")

    finally:
        print("Thank you for using our banking system!")
