

import math
import os


def calculate_total(price, quantity):
    total = price * quantity
    return total


def calculate_discount(amount, discount):
    result = amount - (amount * discount / 100)
    return result


def greet_user(name):
    print("Welcome", name)


class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


def calculate_average(numbers):
    return sum(numbers) / len(numbers)

