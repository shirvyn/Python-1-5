# write a program to list the names of file in the entered directory using os module

# This calls the module
import os  

# object creation
dir = 'c:/'

# setting the function
var = os.listdir(dir)

# prints the files present in the entered directory
for item in var:
    print(item)