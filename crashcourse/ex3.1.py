print(" ******************Answer for question 3.1 ************")
names = ["santosh", "manoj", "dhupi", "debasisbhai", "sai"]
for name in names:
    print(name)
print(" ******************Answer for question 3.2 ************")
for name1 in names:
    print(f"Hello {name1.title()} - You are really awsome")

print(" ******************Answer for question 3.3 ************")

mode_of_transportation =["motorcycle", "car", "scooter", "bus"]
brands = ["Honda", "Mercedez", "Bajaj", "Volvo"]

for  transport, brand in zip(mode_of_transportation,brands):
    print(f"I would like to own a {brand} {transport} .")
