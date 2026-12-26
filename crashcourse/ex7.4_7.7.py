#7-4. Pizza Toppings:
while True:
    topping = input("Enter pizza topping: ")
    if topping == "quit":
        break
    else:
        print(f"I’ll add {topping} to their pizza ")

print("\n")

# 7-5. Movie Tickets:
def movie_ticket():
    while True:
        age = int(input("what is the age of the person: "))
        if age > 0 and age < 3:
            print(f"The ticket is free for {age} year person ")
        elif age >= 3  and age < 12:
            print(f"The ticket is $10 for {age} year person ")
        elif age >= 12:
             print(f"The ticket is $15 for {age} year person ")
        elif age == 0:
            break
movie_ticket()

print("\n")

# 7-6. Three Exits:

active  =  True
while active:
    topping = input("Enter pizza topping: ")
    if topping == "quit":
        active = False
    else:
        print(f"I’ll add {topping} to their pizza ")

active = True
while active:
    age = int(input("what is the age of the person: "))
    if age > 0 and age < 3:
        print(f"The ticket is free for {age} year person ")
    elif age >= 3  and age < 12:
        print(f"The ticket is $10 for {age} year person ")
    elif age >= 12:
            print(f"The ticket is $15 for {age} year person ")
    elif age == 0:
        active = False
#7-7. Infinity:

active  =  True
while active:
    topping = input("Enter pizza topping: ")
    print(f"I’ll add {topping} to their pizza ")

while active:
    age = int(input("what is the age of the person: "))
    if age > 0 and age < 3:
        print(f"The ticket is free for {age} year person ")
    elif age >= 3  and age < 12:
        print(f"The ticket is $10 for {age} year person ")
    elif age >= 12:
            print(f"The ticket is $15 for {age} year person ")


