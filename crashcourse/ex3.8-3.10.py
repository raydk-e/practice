wish_place = ['golden temple', 'kanyakumari', 'ramoji', 'kapilas', 'jaipur']

print(f"The places I wish to visit are : {wish_place} \n")

print(f"The places I wish to visit are in thes orted order are  : {sorted(wish_place)} \n")


print(f"The original list of places I wish to visit are : {wish_place} \n")


print(f"The places I wish to visit are in the reverse sorted order are  : {sorted(wish_place)[::-1]} \n")

print(f"The original list of places I wish to visit are : {wish_place} \n")

wish_place.reverse()

print(f"The places I wish to visit in reverse : {wish_place} \n")

wish_place.reverse()

print(f"The places I wish to visit by reversing the reverse : {wish_place} \n")

wish_place.sort()

print(f"The places I wish to visit in aplhabatic order : {wish_place} \n")

wish_place.sort(reverse=True)

print(f"The places I wish to visit in reverse aplhabatic order : {wish_place} \n")


print(f"The number of places I wish to visit : {len(wish_place)} \n")

print("wish to visit \n")
wish_place.append("kerala")
wish_place.insert(3,"munnar")
for place in wish_place:
    print(place)
print(f"After Addition The number of places I wish to visit : {len(wish_place)} \n")
wish_place[3] = 'kodai cannal'
for place in wish_place:
    print(place)
print(f"After Update The number of places I wish to visit : {len(wish_place)} \n")
wish_place.pop()
for place in wish_place:
    print(place)
print(f"After popping The number of places I wish to visit : {len(wish_place)} \n")
wish_place.remove("jaipur")
for place in wish_place:
    print(place)
print(f"After removing The number of places I wish to visit : {len(wish_place)} \n")

del wish_place[2]

for place in wish_place:
    print(place)
print(f"After delete The number of places I wish to visit : {len(wish_place)} \n")
