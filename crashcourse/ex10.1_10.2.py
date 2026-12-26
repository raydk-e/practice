# 10-1. Learning Python: Open a blank file in your text editor and write a few
# lines summarizing what you’ve learned about Python so far . Start each line
# with the phrase In Python you can... . Save the file as learning_python.txt in the
# same directory as your exercises from this chapter . Write a program that reads
# the file and prints what you wrote three times . Print the contents once by read
# ing in the entire file, once by looping over the file object, and once by storing
# the lines in a list and then working with them outside the with block

filename = "/home/deepak/projects/practice/practice/crashcourse/learning_python.txt"

with open(filename) as file_obj:
    whole_content = file_obj.read()

print(whole_content.rstrip())

with open(filename) as file_obj:
    for line in file_obj:
        print("using this book "+ line.rstrip())

with open(filename) as file_obj:
    lines = file_obj.readlines()
for line in lines:
    print(line.rstrip())


# 10-2. Learning C: You can use the replace() method to replace any word in a
# string with a different word . Here’s a quick example showing how to replace
# 'dog' with 'cat' in a sentence:
# Read in each line from the file you just created, learning_python.txt, and
# replace the word Python with the name of another language, such as C . Print
# each modified line to the screen

with open(filename) as file_obj:
    lines = file_obj.readlines()
for line in lines:
    print(line.replace("Python", "C").rstrip())
