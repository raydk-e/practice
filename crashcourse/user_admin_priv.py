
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

# person1 = Admin('Kalyan','Benerjee', 61, 'MA', ['speaking', 'acting'] )
# person1.describe_user()
# person1.admin_privileges.show_privileges()
