'''
try It yourself
4-13. Buffet: A buffet-style restaurant offers only five basic foods . Think of five
simple foods, and store them in a tuple .
•	Use a for loop to print each food the restaurant offers .
•	Try to modify one of the items, and make sure that Python rejects the
change .
•	The restaurant changes its menu, replacing two of the items with different
foods . Add a block of code that rewrites the tuple, and then use a for
loop to print each of the items on the revised menu
'''

foods = ("rice", "dal", "mix veg", "paneer", "mushroom")
print(f" restaurant offers : ")
for food in foods:
    print(f"  - {food}")

try:
    foods[3] = 'potal kurma'

except TypeError:
    print(" \n Tuple is unable to update individual element\n")
else:
    print(foods)

foods = ("rice", "dal fry", "navartna", "paneer", "mushroom")

print(" \n restaurant offers modified foods: ")
for food in foods:
    print(f"  - {food}")
