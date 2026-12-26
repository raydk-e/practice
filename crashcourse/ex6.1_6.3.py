# 6-1. Person:

person ={'first_name': "Mohan", 'last_name' : "Yadav", 'age' : 67, 'city' :'Indore' }

for key in person:
    print(f"The person's {key} is : {person[key]}")

# 6-2. Favorite Numbers:

numbers = {"Asha": 3, "Badsha": 11, "Debashis": 10, "Manoj": 29, "Sasmita": 1}
for key in numbers:
    print(f"The favorite number of {key} is {numbers[key]}")

# 6-3. Glossary:

words = {
    "del" : "used for deleting element of list",
    "pop" : "used for removing element of list",
    "insert" : "used for inserting element of list at a given position",
    "append" : "used for appending element of list at the last position",
    "get" : "used for getting the valuesof the keys of the dictionary without error if key is not present"
}

for key, value in words.items():
    print(f"{key} : {value}")
    print("\n")

print(words.get('append'))
