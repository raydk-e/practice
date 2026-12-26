# 8-12. Sandwiches: Write a function that accepts a list of items a person wants
# on a sandwich . The function should have one parameter that collects as many
# items as the function call provides, and it should print a summary of the sand
# wich that is being ordered . Call the function three times, using a different num
# ber of arguments each time

def make_sandwitch(*items):
    print("The sandwitch is having following items")
    for item in items:
        print(f"- {item}")


make_sandwitch("paneer", "onion", "capsicum")
make_sandwitch("mushroom", "onion", "lettuce", "chheze")
make_sandwitch("chicken", "lettuce")


# 8-13. User Profile: Start with a copy of user_profile.py from page 153 . Build
# a profile of yourself by calling build_profile(), using your first and last names
# and three other key-value pairs that describe you

def build_profile(**infos):
    user_profile = {}
    for key, value in infos.items():
        user_profile[key] = value
    return user_profile

print(build_profile(first_name = 'Deepak', last_name ='Ray', location = 'Bhadrak'))


# 8-14. Cars: Write a function that stores information about a car in a diction
# ary . The function should always receive a manufacturer and a model name . It
# should then accept an arbitrary number of keyword arguments . Call the func
# tion with the required information and two other name-value pairs, such as a
# color or an optional feature . Your function should work for a call like this one:
# car = make_car('subaru', 'outback', color='blue', tow_package=True)
# Print the dictionary that’s returned to make sure all the information was
# stored correctly
print("\n")
car_detail ={}
def make_car(manufacturer, model,**others):
    car_detail["manufacturer"] = manufacturer
    car_detail["model"] = model
    for key, value in others.items():
        car_detail[key] = value
    return car_detail

car = make_car('subaru', 'outback', color='blue', tow_package=True)
print(car)

