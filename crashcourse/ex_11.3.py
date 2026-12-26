# 11-3. Employee: Write a class called Employee . The __init__() method should
# take in a first name, a last name, and an annual salary, and store each of these
# as attributes . Write a method called give_raise() that adds $5000 to the
# annual salary by default but also accepts a different raise amount .
# Write a test case for Employee . Write two test methods, test_give_
# default_raise() and test_give_custom_raise() . Use the setUp() method so
# you don’t have to create a new employee instance in each test method . Run
# your test case, and make sure both tests pass
import unittest

class Employee():
    def __init__(self, f_name, l_name, annaual_salary):
        self.f_name  =  f_name
        self.l_name = l_name
        self.annual_salary = annaual_salary

    def give_raise(self, raise_amount = 0):
        if raise_amount == 0:
            self.annual_salary += 5000
        if raise_amount != 0:
            self.annual_salary += raise_amount

class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.person1 = Employee("Kalia", "Sahu", 23998)
        self.person2 = Employee("Minati", "Sahu", 25000)
        self.person1.give_raise()
        self.person2.give_raise(3000)

    def test_give_default_raise(self):
        self.assertEqual(self.person1.annual_salary,28998)

    def test_give_custom_raise(self):
        self.assertEqual(self.person2.annual_salary,28000)

if __name__ == "__main__":
    unittest.main()







