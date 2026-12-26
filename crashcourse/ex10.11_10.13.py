# 10-11. Favorite Number: Write a program that prompts for the user’s favorite
# number . Use json.dump() to store this number in a file . Write a separate pro
# gram that reads in this value and prints the message, “I know your favorite
# # number! It’s _____ .”
# import json
# fav_number = int(input("enter your fav number"))

# file = "fav_num.json"

# with open(file, "w") as file_obj:
#     json.dump(fav_number, file_obj)

# with open(file) as file_obj:
#     read_num = json.load(file_obj)

# print(f"I know your favorite # number! It’s {read_num} ")


# 10-12. Favorite Number Remembered: Combine the two programs from
# Exercise 10-11 into one file . If the number is already stored, report the favorite
# number to the user . If not, prompt for the user’s favorite number and store it in a
# file . Run the program twice to see that it works

# import json
# file = "fav_num.json"

# try:
#     with open(file) as file_obj:
#         read_num = json.load(file_obj)
#     print(f"the favorite number already available is {read_num}")
# except FileNotFoundError:
#     fav_number = int(input("enter your fav number"))
#     with open(file, "w") as file_obj:
#         json.dump(fav_number, file_obj)
#     print(f"We have remembered your favorite number")

# 10-13. Verify User: The final listing for remember_me.py assumes either that the
# user has already entered their username or that the program is running for the
# first time . We should modify it in case the current user is not the person who
# last used the program .
# Before printing a welcome back message in greet_user(), ask the user if
# this is the correct username . If it’s not, call get_new_username() to get the correct
# username

import json
def get_new_username(name):
    file = "crashcourse/user_name.json"
    with open (file, "w") as file_obj:
        json.dump(name, file_obj)
    with open (file) as file_obj:
        return json.load(file_obj)



def greet_user():
    user_file = "crashcourse/user_name.json"
    current_user = input("who is the current user: ")
    try:
        with open(user_file) as file_obj:
            stored_user = json.load(file_obj)
    except (FileNotFoundError, json.JSONDecodeError):
        new_name = get_new_username(current_user)

    else:
        if stored_user == current_user:
            print(f"Welcome back {current_user }")
        else:
            new_name = get_new_username(current_user)
            print(f"Welcome {new_name}. Your name is saved now")


greet_user()
