
import random
import datetime


def divide_numbers(a, b):
    result = a / b
    return result


def check_even(number):
    if number % 2 == 0:
        return True
    else:
        return False


class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            return self.balance
        else:
            print("Insufficient balance")


def find_maximum(numbers):
    maximum = max(numbers)
    return maximum
