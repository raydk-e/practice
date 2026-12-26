
#6-7. People:
person1 ={'first_name': "Mohan", 'last_name' : "Yadav", 'age' : 67, 'city' :'Indore' }
person2 ={'first_name': "Revanth", 'last_name' : "Reddy", 'age' : 57, 'city' :'Hyderabad' }
person3 ={'first_name': "Vijay", 'last_name' : "Sethupathi", 'age' : 53, 'city' :'Chennai' }

persons =[person1,person2,person3]

for person in persons:
    print(f"person's age is {person['age']} and lives in city {person['city']}")

#6-8. Pets:
print("\n")
pappu ={"animal": "dog", "owner": "titu"}
chanda={"animal": "cow", "owner": "bula"}
kitty={"animal": "cat", "owner": "tikina"}

pets = [pappu, chanda, kitty]

for pet in pets:
    print(f"pet is a {pet["animal"]} and the owner is {pet['owner']}")

#6-9. Favorite Places:
print("\n")

favorite_places ={"kalandi": "santhia pola", "bana": "Huripada", "kalu banerjee": "mandap"}
for name, place in favorite_places.items():
    print(f"{name}'s favorite place is {place}")

#6-10. Favorite Numbers:
print("\n")
numbers = {"Asha": [3,5], "Badsha": [11,7], "Debashis": [10,1], "Manoj": [29,4], "Sasmita": [1, 10]}

for name, number in numbers.items():
    print(f" {name}'s favorite numbers are {number} ")


#6-11. Cities:
print("\n")

cities = {
    "delhi":{"country": "India", "populaton": 200000000, "fact": ["having qutab minar", "having lotus temple"]},
    "dubai":{"country": "UAE", "populaton": 4000000, "fact":"having Burj Khalifa"},
    "San Fancisco":{"country": "USA", "populaton": 1200000, "fact":"having Golden Gate Bridge"}

}
for city, info in cities.items():
    print(city)
    for k, v in info.items():
        print(f"    {k} : {v}")


#6-12. Extensions:


