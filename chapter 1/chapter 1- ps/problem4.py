import os

# specify the directory
directory = 'c:/'

# list all the files and directory in the specified path
var1 = os.listdir(directory)

# print the list of files in the specified path
for item in var1:
    print(item)
