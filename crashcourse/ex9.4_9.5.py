# 9-4. Number Served: Start with your program from Exercise 9-1 (page 166) .
# Add an attribute called number_served with a default value of 0 . Create an
# instance called restaurant from this class . Print the number of customers the
# restaurant has served, and then change this value and print it again .
# Add a method called set_number_served() that lets you set the number
# of customers that have been served . Call this method with a new number and
# print the value again .
# Add a method called increment_number_served() that lets you increment
# the number of customers who’ve been served . Call this method with any num
# ber you like that could represent how many customers were served in, say, a
# day of business

class Restaurant():

    def __init__(self,restaurant_name,cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print( f" Here is the restauran named {self.restaurant_name.title()}")
        print( f" The cuisine types available here is  {self.cuisine_type.title()}")

    def open_restaurant(self):
        print(f" The restuarant {self.restaurant_name.title()} is opened ")

    def customer_served(self):
        print(" The hotel served " , self.number_served , "customers")

    def set_number_served(self,cust_num):
        if cust_num > self.number_served:
            self.number_served = cust_num
    def increment_number_served(self, inc_num):
        self.number_served +=inc_num


restaurant1 = Restaurant("prachi", "odia")

restaurant1.describe_restaurant()
restaurant1.open_restaurant()
restaurant1.customer_served()
restaurant1.set_number_served(9)
restaurant1.customer_served()
restaurant1.increment_number_served(6)
restaurant1.customer_served()

# 9-5. Login Attempts: Add an attribute called login_attempts to your User
# class from Exercise 9-3 (page 166) . Write a method called increment_
# login_attempts() that increments the value of login_attempts by 1 . Write
# another method called reset_login_attempts() that resets the value of login_
# attempts to 0 .
# Make an instance of the User class and call increment_login_attempts()
# several times . Print the value of login_attempts to make sure it was incremented
# properly, and then call reset_login_attempts() . Print login_attempts again to
# make sure it was reset to 0

class User():
    def __init__(self,first_name,last_name, age, qual, skills=None ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.qual = qual
        self.skill = skills if skills is not None else []
        self.login_attempts = 0
    def describe_user(self):
        print(f"The person named {self.first_name.title()} {self.last_name.title()} is {self.qual}")
        print("His age is ", self.age)
        print("His skill is ", self.skill)
        print("\n")

    def greet_user(self):
        print( f" Welcome to out company Mr.{self.first_name.title()} {self.last_name.title()} ")
        print("\n")

    def increment_login_attempts(self):
        self.login_attempts +=1
        print("The number of log in attempts are: ", self.login_attempts)

    def reset_login_attempts(self):
        self.login_attempts = 0
        print("The  log in attempts is  reset to: ", self.login_attempts)


person1 = User('Kalyan','Benerjee', 61, 'MA', ['speaking', 'acting'] )
person2 = User('Mahua','Moitra', 49, 'BA', ['speaking', 'fighting'] )
person3 = User('Praniti','Sindhe', 49, 'LLB', 'debating' )

person1.increment_login_attempts()
person1.increment_login_attempts()
person1.increment_login_attempts()
person1.increment_login_attempts()
person1.reset_login_attempts()
