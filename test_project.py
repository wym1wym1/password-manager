import csv
from project import check_password
from project import add_object
from project import update_object
from project import remove_object

FIELDS = ["website", "email", "username", "password"]
with open("test_accounts.csv", "w", newline="") as file:
    csv.DictWriter(file, fieldnames=FIELDS).writeheader()



def test_add_object(monkeypatch):
    answers = iter([
        "google.com",
        "test@gmail.com",
        "testuser",
        "Hello123"
    ])

    monkeypatch.setattr('builtins.input', lambda _:next(answers))

    add_object(filename='test_accounts.csv')

    with open('test_accounts.csv', newline='') as file:
        rows = list(csv.DictReader(file))

    assert rows[0]['website'] == 'google.com'
    assert rows[0]['email'] == 'test@gmail.com'
    assert rows[0]['username'] == 'testuser'
    assert rows[0]['password'] == 'Hello123'


def test_update_object(monkeypatch):
    answers = iter([
        'google.com',
        '2',
        'new@gmail.com'
    ])

    monkeypatch.setattr('builtins.input', lambda _:next(answers))

    update_object(filename='test_accounts.csv')

    with open('test_accounts.csv', newline='') as file:
            rows = list(csv.DictReader(file))

    assert rows[0]['email'] == 'new@gmail.com'

def test_remove_object(monkeypatch):
    answers = iter([
          'google.com'
     ])

    monkeypatch.setattr('builtins.input', lambda _:next(answers))

    remove_object(filename='test_accounts.csv')

    with open('test_accounts.csv', newline='') as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 0 




def test_password_strong():
    assert check_password('Hello123') == 'Hello123'

