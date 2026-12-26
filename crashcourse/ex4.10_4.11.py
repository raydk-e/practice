places = ['golden temple', 'kanyakumari', 'ramoji', 'kapilas', 'jaipur', 'mahabalipuram']

print(f"The first three items in the list are: {places[:3]}\n")

print(f"Three items from the middle of the list are:  {places[2:5]}\n")


print(f"The last three items in the list are:   {places[-3:]}\n")

pizzas =["chicken", "paneer", "peporoni"]

friend_pizzas = pizzas[:]

pizzas.append("corn")
friend_pizzas.append("cheese")

for pizza in pizzas:
    print(f"My favorite pizzas are: {pizza}")

print("\n")
for pizza in friend_pizzas:
    print(f"My friend’s favorite pizzas are: {pizza}")

print("\n")
print("My favorite pizzas are")
for pizza in pizzas:
    print(f"- {pizza}")
print("\n")
print("My friend’s favorite pizzas are:")
for pizza in friend_pizzas:
    print(f"- {pizza}")

