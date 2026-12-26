#6-4. Glossary 2:
words = {
    "del" : "used for deleting element of list",
    "pop" : "used for removing element of list",
    "insert" : "used for inserting element of list at a given position",
    "append" : "used for appending element of list at the last position",
    "get" : "used for getting the valuesof the keys of the dictionary without error if key is not present",
    "sort" : "helps in sorting the list",
    "items" : "helps in looping through dictionary with keys and values",
    "keys" : "helps in looping through dictionary with keys",
    "values" : "helps in looping through dictionary with values",
    "set" : "Helps in making the element in a list unique"
}

for k, v in words.items():
 print(k + " : " + v )

print("\n")
#6-5. Rivers:

rivers ={
    'nile': 'egypt',
    'thames': 'england',
    'ganga': 'india'
}

for river, country in rivers.items():
    print(f"{river.title()} runs through {country.title()}")

for river in rivers.keys():
    print(river)

for country in rivers.values():
    print(country)


print("\n")

#6-6. Polling: U
favorite_languages = {
'jen': 'python',
    'sarah': 'c',
    'Edward': 'ruby',
    'Phil': 'python',
    }
for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " +
        language.title() + ".")

names = ['Jen', 'Sarah', 'Pinky', 'Aayush', 'alok', 'edward']
for name in names:
    if name.lower() in favorite_languages:
        print(f"Hi {name}, Thanks for responding")
    else:
        print(f"Hi {name}, Please take the poll")
