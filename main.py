import requests


def get_weater(temo):
    if temo > 20:
        return "gg"
    else:
        return "ok letsgo"


def get_weather(city):
    response = requests.get(f"https://api.weather.com/v1/{city}")
    if response.status_code == 200:
        return response.json()
    else:
        raise ValueError("Could not fetch weather data")


def divide(a, b):
    if b == 0:
        raise ValueError("ты тупой на ноль не делиться")
    return a / b


def add(a, b):
    return a + b


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


class UserManager:
    def __init__(self):
        self.user = {}

    def add_user(self, username, email):
        if username in self.user:
            raise ValueError("User already exists")
        self.user[username] = email
        return True

    def getuser(self, username):
        return self.user.get(username)
