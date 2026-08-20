import os
import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An exception occurred: {err}")

    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @staticmethod
    def verify_pin(account):
        """Verify PIN for a given account. Returns True if correct."""
        attempts = 3
        while attempts > 0:
            entered_pin = int(input("Enter your PIN: "))
            if entered_pin == account['pin']:
                print("PIN verified successfully!")
                return True
            else:
                attempts -= 1
                print(f"Incorrect PIN. {attempts} attempt(s) remaining.")
        print("Too many incorrect attempts. Access denied.")
        return False

    @staticmethod
    def find_account():
        """Find an account by account number. Returns account dict or None."""
        acc_no = int(input("Enter your account number: "))
        for account in Bank.data:
            if account['accountNo'] == acc_no:
                return account
        print("Account not found.")
        return None

    def create_account(self):
        pin = int(input("Tell me your 4 digit pin :- "))
        if len(str(pin)) != 4:
            print("PIN must be exactly 4 digits.")
            return

        confirm_pin = int(input("Confirm your 4 digit pin :- "))
        if pin != confirm_pin:
            print("PINs do not match. Account creation failed.")
            return

        data = {
            "name": input("Tell me your name :- "),
            "age": int(input("Tell me your age: ")),
            "email": input("Tell me your email :- "),
            "pin": pin,
            "accountNo": random.randint(10000000, 99999999),
            "balance": 0
        }

        if data['age'] < 18:
            print("Sorry, you must be 18 or older to create an account.")
            return

        print("\nAccount has been created successfully!")
        for key, value in data.items():
            print(f"{key} : {value}")
        print("Please note down your account number.")

        Bank.data.append(data)
        Bank.update()

    def update_pin(self):
        """Update PIN after verifying the old one."""
        account = Bank.find_account()
        if not account:
            return

        print("Please verify your current PIN first.")
        if not Bank.verify_pin(account):
            return

        new_pin = int(input("Enter your new 4 digit PIN: "))
        if len(str(new_pin)) != 4:
            print("New PIN must be exactly 4 digits.")
            return

        confirm_new_pin = int(input("Confirm your new 4 digit PIN: "))
        if new_pin != confirm_new_pin:
            print("PINs do not match. PIN update failed.")
            return

        account['pin'] = new_pin
        Bank.update()
        print("PIN updated successfully!")


user = Bank()
print("\n--- Welcome to the Bank ---")
print("Press 1 for creating an account")
print("Press 2 for Deposit money in the bank")
print("Press 3 for withdrawing the money")
print("Press 4 for account details")
print("Press 5 for updating your PIN")
print("Press 6 for deleting your account")

check = int(input("\nTell me your response: "))

if check == 1:
    user.create_account()
elif check == 5:
    user.update_pin()
