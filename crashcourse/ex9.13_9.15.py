# 9-13. OrderedDict Rewrite: Start with Exercise 6-4 (page 108), where you
# used a standard dictionary to represent a glossary . Rewrite the program using
# the OrderedDict class and make sure the order of the output matches the order
# in which key-value pairs were added to the dictionary

from collections import OrderedDict

words = OrderedDict()

words['del'] = "used for deleting element of list"
words['pop'] = "uused for removing element of list"
words['insert'] = "used for inserting element of list at a given position"
words['append'] = "used for appending element of list at the last positiont"
words['get'] = "used for getting the valuesof the keys of the dictionary without error if key is not present"

for word, meaning in words.items():
    print(word , ' : ', meaning)


# 9-14. Dice: The module random contains functions that generate random num
# bers in a variety of ways . The function randint() returns an integer in the
# range you provide . The following code returns a number between 1 and 6:
# from random import randint
# x = randint(1, 6)
# Make a class Die with one attribute called sides, which has a default
# value of 6 . Write a method called roll_die() that prints a random number
# between 1 and the number of sides the die has . Make a 6-sided die and roll
# it 10 times .
# Make a 10-sided die and a 20-sided die . Roll each die 10 times
from random import randint
class Die():
    def __init__(self, sides = 6):
        self.sides = sides

    def roll_die(self):
        print(randint(1,self.sides))

die_6 = Die(6)
die_10 = Die(10)
die_20 = Die(20)
dies = [die_6, die_10, die_20]
i  = 0
for die in dies:
    while True:
        die.roll_die()
        i+=1
        if i == 10:
            i=0
            break
# 9-15. Python Module of the Week: One excellent resource for exploring the
# Python standard library is a site called Python Module of the Week . Go to
# http://pymotw.com/ and look at the table of contents . Find a module that
# looks interesting to you and read about it, or explore the documentation of
# the collections and random modules

import argparse

parser = argparse.ArgumentParser(description='Short Sample app')

parser.add_argument('-a', action="store_true", default=False)
parser.add_argument('-b', action="store",dest="b")
parser.add_argument("-c", action="store", dest="c", type=int)

print(parser.parse_args(['-a', '-bdal', '-c','24']))

