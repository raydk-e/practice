# 9-6. Ice Cream Stand: An ice cream stand is a specific kind of restaurant . Write
# a class called IceCreamStand that inherits from the Restaurant class you wrote
# in Exercise 9-1 (page 166) or Exercise 9-4 (page 171) . Either version of
# the class will work; just pick the one you like better . Add an attribute called
# flavors that stores a list of ice cream flavors . Write a method that displays
# these flavors . Create an instance of IceCreamStand, and call this method

class Restaurant():
    def __init__(self,restaurant_name,cuisine_type):
            self.restaurant_name = restaurant_name
            self.cuisine_type = cuisine_type


    def describe_restaurant(self):
        print( f" Here is the restauran named {self.restaurant_name.title()}")
        print( f" The cuisine types available here is  {self.cuisine_type.title()}")

    def open_restaurant(self):
        print(f" The restuarant {self.restaurant_name.title()} is opened ")

    def available_flavors(self):
         print("follwoing flavor ice creams are available", self.flavors)


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, *flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
    def available_flavors(self):
             print(f"This {self.restaurant_name} serves follwoing flavor ice-creams {list(self.flavors)}")

IceCreamStand1 = IceCreamStand("prachi","indian", "choco", "vanilla", "butterscotch" )
IceCreamStand1.available_flavors()

# 9-7. Admin: An administrator is a special kind of user . Write a class called
# Admin that inherits from the User class you wrote in Exercise 9-3 (page 166)
# or Exercise 9-5 (page 171) . Add an attribute, privileges, that stores a list
# of strings like "can add post", "can delete post", "can ban user", and so on .
# Write a method called show_privileges() that lists the administrator’s set of
# privileges . Create an instance of Admin, and call your method

# class User():
#     def __init__(self,first_name,last_name, age, qual, skills=None ):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.qual = qual
#         self.skill = skills if skills is not None else []
#     def describe_user(self):
#         print(f"The person named {self.first_name.title()} {self.last_name.title()} is {self.qual}")
#         print("His age is ", self.age)
#         print("His skill is ", self.skill)
#         print("\n")

#     def greet_user(self):
#         print( f" Welcome to out company Mr.{self.first_name.title()} {self.last_name.title()} ")
#         print("\n")


# class Admin(User):
#      def __init__(self,first_name,last_name, age, qual, skills=None,*privileges ):
#         super().__init__(first_name,last_name, age, qual, skills)
#         self.privileges = privileges
#      def show_privileges(self):
#         print(f"the user {self.first_name} {self.last_name} is having following privileges: ")
#         print(f"{list(self.privileges)}")

# person1 = Admin('Kalyan','Benerjee', 61, 'MA', ['speaking', 'acting'],"can add post", "can delete post", "can ban user"  )
# person1.show_privileges()


# 9-8. Privileges: Write a separate Privileges class . The class should have one
# attribute, privileges, that stores a list of strings as described in Exercise 9-7 .
# Move the show_privileges() method to this class . Make a Privileges instance
# as an attribute in the Admin class . Create a new instance of Admin and use your
# method to show its privileges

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


class Privileges():
    def __init__(self,privileges=["can add post", "can delete post", "can ban user"]):
        self.privileges =  privileges if privileges is not None else []

    def show_privileges(self):
        # print(f"the user {self.first_name} {self.last_name} is having following privileges: ")
        print("Is having folloiwng priveleges")
        for privilege in self.privileges:

            print(f"- {privilege}")

class Admin(User):
     def __init__(self,first_name,last_name, age, qual, skills=None ):
        super().__init__(first_name,last_name, age, qual, skills)
        self.admin_privileges = Privileges()

person1 = Admin('Kalyan','Benerjee', 61, 'MA', ['speaking', 'acting'] )
person1.describe_user()
person1.admin_privileges.show_privileges()

# 9-9. Battery Upgrade: Use the final version of electric_car.py from this section .
# Add a method to the Battery class called upgrade_battery() . This method
# should check the battery size and set the capacity to 85 if it isn’t already .
# Make an electric car with a default battery size, call get_range() once, and
# then call get_range() a second time after upgrading the battery . You should
# see an increase in the car’s range

class Car():
    """A simple attempt to represent a car."""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    def get_descriptive_name(self):
        long_name = str(self.year) + ' ' + self.make + ' ' + self.model
        return long_name.title()
    def read_odometer(self):
        print("This car has " + str(self.odometer_reading) + " miles on it.")
    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, miles):
        self.odometer_reading += miles
class Battery():
    """A simple attempt to model a battery for an electric car."""
    def __init__(self, battery_size=70):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print("This car has a " + str(self.battery_size) + "-kWh battery.")

    def upgrade_battery(self):
        if self.battery_size < 85:
            self.battery_size = 85



    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 70:
            range = 240
        elif self.battery_size == 85:
            range = 270
        message = "This car can go approximately " + str(range)
        message += " miles on a full charge."
        print(message)


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """Initialize attributes of the parent class."""
        super().__init__(make, model, year)
        self.battery = Battery()

my_tiago = ElectricCar("tiago", "zx", 2026)

my_tiago.battery.get_range()
my_tiago.battery.upgrade_battery()
my_tiago.battery.get_range()
