
import unittest
import importlib.util
from pathlib import Path


SAMPLE_DIR = Path(__file__).resolve().parents[1] / "sample_files"


def load_module(module_name, file_name):
    file_path = SAMPLE_DIR / file_name

    spec = importlib.util.spec_from_file_location(
        module_name, file_path
    )

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


sample1 = load_module("sample1", "sample1.py")
sample2 = load_module("sample2", "sample2.py")


class TestSample1(unittest.TestCase):

    def test_calculate_total(self):
        self.assertEqual(sample1.calculate_total(100, 2), 200)

    def test_calculate_discount(self):
        self.assertEqual(sample1.calculate_discount(100, 10), 90)

    def test_calculate_average(self):
        self.assertEqual(sample1.calculate_average([10, 20, 30]), 20)

    def test_average_empty_list(self):
        with self.assertRaises(ZeroDivisionError):
            sample1.calculate_average([])

    def test_employee_creation(self):
        employee = sample1.Employee("Ankitha", 30000)
        self.assertEqual(employee.name, "Ankitha")
        self.assertEqual(employee.salary, 30000)


class TestSample2(unittest.TestCase):

    def test_divide_numbers(self):
        self.assertEqual(sample2.divide_numbers(10, 2), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            sample2.divide_numbers(10, 0)

    def test_check_even(self):
        self.assertTrue(sample2.check_even(4))
        self.assertFalse(sample2.check_even(5))

    def test_bank_deposit(self):
        account = sample2.BankAccount("Ankitha", 1000)
        self.assertEqual(account.deposit(500), 1500)

    def test_bank_withdraw(self):
        account = sample2.BankAccount("Ankitha", 1000)
        self.assertEqual(account.withdraw(300), 700)

    def test_find_maximum(self):
        self.assertEqual(sample2.find_maximum([10, 50, 20]), 50)

    def test_find_maximum_empty_list(self):
        with self.assertRaises(ValueError):
            sample2.find_maximum([])


if __name__ == "__main__":
    unittest.main()
