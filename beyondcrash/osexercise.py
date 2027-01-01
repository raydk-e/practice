import os
print("The present working directory is : ", os.getcwd())

# 2. /** The exercist to list the directory and files and count particular file type **/
# ----------------------------------------------------------------------------------- #
# path = "/home/deepak/projects/"
# py_count = 0
# for item in os.listdir(path):
#     print(item)
#     file_ext = item.split('.')
#     if len(file_ext)>1 and file_ext[1] == 'py':
#         print("     python file ---- ", item)
#         py_count += 1
# print("total python files are:", py_count)

# 3. Create a directory

# try:
#     newdr = os.rmdir("os_ex/new.txt")
# except FileNotFoundError as er:
#     print (er)

# print all env path
# for item in os.environ.items():
#     print(item)

fd = os.open("example.txt", os.O_CREAT |os.O_WRONLY )

os.write(fd, b" Testing os module")


