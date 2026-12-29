import random 
import csv
from tabulate import tabulate



alphabet = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

digits = list("0123456789")

special_characters = list("!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~")
GREEN = "\033[92m"
RED   = "\033[91m"
CYAN  = "\033[96m"
RESET = "\033[0m"

def main():
    make_file()
    choices = {
        '1': show_object,
        '2': add_object,
        '3': remove_object,
        '4': update_object
    }

    print(
    "What would you like to do?\n"
    "Show your accounts: 1\n"
    "Add a new account: 2\n"
    "Remove an account: 3\n"
    "Update an account: 4")

    choice = input("- ")

    user_choice = choices.get(choice)

    if user_choice:
        user_choice()
    else:
        print(f"{RED}Invalid choice!{RESET}")

def make_file(filename='accounts.csv'):
    FIELDS = ["website", "email", "username", "password"]
    try:
        with open(filename, "x", newline="") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()
    except FileExistsError:
        pass


def add_object(filename='accounts.csv'):
    website = input('Enter Website: ')
    email = input('Enter Email: ')
    username = input('Enter Username: ')
    password = check_password(input('Enter Password: '))




    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            website,
            email,
            username,
            password
        ])
    print(f"{GREEN}Account added successfully!{RESET}")

    

def show_object(filename='accounts.csv'):
    with open(filename, newline="") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

    if not rows:
        print(f'{RED}No accounts found!{RESET}')
    else:
        print(tabulate(rows, headers="keys", tablefmt="rounded_grid"))


def check_password(password):
    length = len(password)
    rules = [
    length >= 5,
    any(char.isdigit() for char in password),
    any(char.isupper() for char in password),
    ]

    if all(rules):
         return password
    else:
        _ = input('We detected your password might be weak. Would you like a stronger one?\n(Y/N)- ').lower()
        if _ == 'y':
            newpass = ''
            for i in range(3):
                newpass += random.choice(alphabet)
                newpass += random.choice(digits)
                newpass += random.choice(special_characters)
            return newpass
        else:
            return password
         

def remove_object(filename='accounts.csv'):
    show_object(filename='accounts.csv')

    with open(filename, newline='') as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    to_remove = input('Enter the website to remove: ')

    new_rows = [row for row in rows if row["website"].lower() != to_remove.lower()]

    if len(new_rows) == len(rows):
         print('Website not found!')
         return 

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "website", "email", "username", "password"
        ])
        writer.writeheader()
        writer.writerows(new_rows)

        print("Account removed successfully!") 


def update_object(filename='accounts.csv'):
    show_object(filename='accounts.csv')

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    to_update = input('Enter the website you want to update: ')
       
    website = [
        row for row in rows
        if row["website"].lower() == to_update.lower()
    ]

    if not website:
        print('Website not found!')
        return 

    row = website[0]

    print("1- Website\n2- Email\n3- Password\n4- Username")

    fields = {
        '1':"website",
        '2':"email",
        '3':"password",
        '4':"username"
    }

    while True:
        choice = input('Field to change: ')
        if choice not in fields:
            print('Invalid choice')
            continue 
        else:
            break

    field = fields[choice]

    row[field] = input(f"Enter the new {field}: ")

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "website", "email", "username", "password"
        ])
        writer.writeheader()
        writer.writerows(rows)

    print("Account updated successfully!")



 
if __name__ == "__main__":
    main()

