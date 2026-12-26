#7-8. Deli:

sandwich_orders = ["chicken", "veg", "paneer", "tuna"]

finished_sandwiches = []

while sandwich_orders:
    order = sandwich_orders.pop()
    print(f"I made your {order} sandwich")
    finished_sandwiches.append(order)

print("\n")
print("following sandwitch have been prepared")
for finish in finished_sandwiches:
    print(finish)

print("\n")
#7-9. No Pastrami:

sandwich_orders = ["chicken","pastrami", "veg", "pastrami", "paneer", "pastrami","tuna"]
finished_sandwiches= []
print("deli has run out of pastram")
while sandwich_orders:
    order = sandwich_orders.pop()
    if order != "pastrami":
        print(f"I made your {order} sandwich")
        finished_sandwiches.append(order)

print("\n")
print("following sandwitch have been prepared")
for finish in finished_sandwiches:
    print(finish)

print("\n")
#7-10. Dream Vacation: Write a program that polls users about their dream
# vacation . Write a prompt similar to If you could visit one place in the world,
# where would you go? Include a block of code that prints the results of the poll

dream_vacation = {}

ask = True

while ask:
    name  = input("Whats your name: ")
    place = input("What place you want to visit: ")

    dream_vacation[name] = place

    more_ask = input("\n do you want to ask one more person - (Yes or No): ")
    if more_ask.lower() == "no":
        ask = False

for name, place in dream_vacation.items():
    print(f"{name.title()} dream vacation place is {place.title()}")
