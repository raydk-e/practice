# 10-6. Addition: One common problem when prompting for numerical input
# occurs when people provide text instead of numbers . When you try to convert
# the input to an int, you’ll get a TypeError . Write a program that prompts for
# two numbers . Add them together and print the result . Catch the TypeError if
# either input value is not a number, and print a friendly error message . Test your
# program by entering two numbers and then by entering some text instead of a
# number
# try:
#     num1 = int(input("Enter the first number: "))
#     num2 = int(input("Enter the second number: "))

# except ValueError:
#     print("Non Numeric variable can't be used for addition")
# else:
#     print(f" {num1 + num2}")

# # 10-7. Addition Calculator: Wrap your code from Exercise 10-6 in a while loop
# # so the user can continue entering numbers even if they make a mistake and
# # enter text instead of a number
# counter =0
# while True:
#     counter +=1
#     if counter > 5:
#         print("Done for five times")
#         break
#     try:
#         num1 = int(input("Enter the first number: "))
#         num2 = int(input("Enter the second number: "))

#     except ValueError:
#         print("Non Numeric variable can't be used for addition")
#     else:
#         print(f" {num1 + num2}")

# 10-8. Cats and Dogs: Make two files, cats.txt and dogs.txt . Store at least three
# names of cats in the first file and three names of dogs in the second file . Write
# a program that tries to read these files and print the contents of the file to the
# screen . Wrap your code in a try-except block to catch the FileNotFound error,
# and print a friendly message if a file is missing . Move one of the files to a dif
# ferent location on your system, and make sure the code in the except block
# executes properly

# file_name1 = "crashcourse/cats.txt"
# file_name2 = "crashcourse/dogs.txt"

# files = [file_name1, file_name2]

# for file in files:
#     try:
#         with open(file) as file_obj:
#             content = file_obj.readlines()
#     except FileNotFoundError:
#         print(f"{file} is not available at the given place")
#     else:
#         for line in content:
#             print(line.rstrip())
#     print("\n")
# 10-9. Silent Cats and Dogs: Modify your except block in Exercise 10-8 to fail
# silently if either file is missing
file_name1 = "crashcourse/cats.txt"
file_name2 = "crashcourse/dogs.txt"

files = [file_name1, file_name2]

for file in files:
    try:
        with open(file) as file_obj:
            content = file_obj.readlines()
    except FileNotFoundError:
        pass
    else:
        for line in content:
            print(line.rstrip())
    print("\n")
# 10-10. Common Words: Visit Project Gutenberg (http://gutenberg.org/ )
# and find a few texts you’d like to analyze . Download the text files for these
# works, or copy the raw text from your browser into a text file on your
# computer .
# You can use the count() method to find out how many times a word or
# phrase appears in a string . For example, the following code counts the number
# of times 'row' appears in a string:
# >>> line = "Row, row, row your boat"
# >>> line.count('row')
# 2
# >>> line.lower().count('row')
# 3
# Notice that converting the string to lowercase using lower() catches
# all appearances of the word you’re looking for, regardless of how it’s
# formatted .
# Write a program that reads the files you found at Project Gutenberg and
# determines how many times the word 'the' appears in each text

file_name = "crashcourse/gutenberg.txt"
total_count = 0
try:
    with open(file_name) as file_obj:
        lines = file_obj.readlines()
except FileNotFoundError:
    pass
else:
    for line in lines:
        cnt = line.lower().count(" the ")
        total_count += cnt
print(f"total number of times 'the' is present in the {file_name.split("/")[1]} : {total_count}")
