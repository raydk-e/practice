# 9-1. Restaurant: Make a class called Restaurant . The __init__() method for
# Restaurant should store two attributes: a restaurant_name and a cuisine_type .
# Make a method called describe_restaurant() that prints these two pieces of
# information, and a method called open_restaurant() that prints a message indi
# cating that the restaurant is open .
# Make an instance called restaurant from your class . Print the two attri
# butes individually, and then call both methods

class Restaurant():

    def __init__(self,restaurant_name,cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print( f" Here is the restauran named {self.restaurant_name.title()}")
        print( f" The cuisine types available here is  {self.cuisine_type.title()}")

    def open_restaurant(self):
        print(f" The restuarant {self.restaurant_name.title()} is opened ")


restaurant1 = Restaurant("prachi", "odia")

print("The name of the restuarant 1 is " + restaurant1.restaurant_name.title())
print("The cuisine available restuarant 1 is " + restaurant1.cuisine_type.title())

restaurant1.describe_restaurant()
restaurant1.open_restaurant()

# 9-2. Three Restaurants: Start with your class from Exercise 9-1 . Create three
# different instances from the class, and call describe_restaurant() for each
# instance

restaurant2 = Restaurant("Aheli", "bengali")
restaurant3 = Restaurant("Sarvana", "Tamil")
restaurant4 = Restaurant("Paradise", "Hyderabadi")

restaurant2.describe_restaurant()
restaurant3.describe_restaurant()
restaurant4.describe_restaurant()

# 9-3. Users: Make a class called User . Create two attributes called first_name
# and last_name, and then create several other attributes that are typically stored
# in a user profile . Make a method called describe_user() that prints a summary
# of the user’s information . Make another method called greet_user() that prints
# a personalized greeting to the user .
# Create several instances representing different users, and call both methods
# for each user
class User():
    def __init__(self,first_name,last_name, age, qual, skills=None ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.qual = qual
        self.skill = skills if skills is not None else []
    def describe_user(self):
        print(f"The person named {self.first_name.title()} {self.last_name.title()} is {self.qual}")
        print("His age is ", self.age)
        print("His skill is ", self.skill)
        print("\n")

    def greet_user(self):
        print( f" Welcome to out company Mr.{self.first_name.title()} {self.last_name.title()} ")
        print("\n")

person1 = User('Kalyan','Benerjee', 61, 'MA', ['speaking', 'acting'] )
person2 = User('Mahua','Moitra', 49, 'BA', ['speaking', 'fighting'] )
person3 = User('Praniti','Sindhe', 49, 'LLB', 'debating' )

person1.describe_user()
person1.greet_user()
person2.describe_user()
person2.greet_user()
person3.describe_user()
person3.greet_user()

