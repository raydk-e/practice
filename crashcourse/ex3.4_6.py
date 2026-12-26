invitee = ['manoj', 'santosh', 'dhupi', 'aja']

for name in invitee:
    print(f" Hello {name.title()} - I invite you to dinner on 7th Nov 7:30 PM .")

print("\n")
absent = 'dhupi'


if  absent in invitee:
    print(f"{absent.title()} will not be able to come")
    i =  invitee.index(absent)
    invitee[i] ="Debasish Bhai"
for name in invitee:
    print(f" Hello {name.title()} - I invite you to dinner on 7th Nov 7:30 PM .")

print("\n")
print(" Hey Guys found a bigger dinner Table, so adding more people")

print("\n")
invitee.insert(0, "Aklanta")

invitee.insert(2,"Rajendra")

invitee.append("Dillip")


for name in invitee:
    print(f" Hello {name.title()} - I invite you to dinner on 7th Nov 7:30 PM .")
print("\n")
print("Friend table will not arrive on time space is only available for three people only")
print("\n")
while len(invitee) > 2:
    remove_name = invitee.pop()
    print(f"Sorry {remove_name.title()} due to inconvinience at hotel I am cancelling the invitation ")

print("\n")
for name in invitee:
    print(f" Hello {name.title()} - I still invite you to dinner on 7th Nov 7:30 PM .")
print("\n")

del invitee[:]

print(f"The list of invitee is {invitee}")

