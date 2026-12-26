# 10-3. Guest: Write a program that prompts the user for their name . When they
# respond, write their name to a file called guest.txt

name = input("enter your name: ")
file_name =  "guest.txt"

with open(file_name,'w') as file_obj:
    file_obj.write(name)
with open(file_name,'r') as file_obj:
    for line in file_obj:
        print(line.rstrip())

# 10-4. Guest Book: Write a while loop that prompts users for their name . When
# they enter their name, print a greeting to the screen and add a line recording
# their visit in a file called guest_book.txt . Make sure each entry appears on a
# new line in the file

file_name =  "/home/deepak/projects/practice/practice/crashcourse/guest_book.txt"
while True:
    name = input("enter your name: ")
    if name == "exit":
        break
    print(f"Hello {name}. Welcome to Odisha")
    with open(file_name,'a') as file_obj:
        file_obj.write(f"{name}\n")

with open(file_name,'r') as file_obj:
    for line in file_obj:
        print(line.rstrip())


# 10-5. Programming Poll: Write a while loop that asks people why they like
# programming . Each time someone enters a reason, add their reason to a file
# that stores all the responses

file_name = "interest.txt"

while True:
    why_like = input("why do you like programming ?")
    if why_like == "exit":
        break
    with open(file_name, "a") as file_obj:
        file_obj.write(f"{why_like}\n")

with open(file_name, "r") as file_obj:
    for line in file_obj:
        print( "-", line.rstrip())
