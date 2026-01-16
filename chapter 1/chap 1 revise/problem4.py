# Print the files that are in the entered directory
# we have to use the os module here
# here i learned about the os module 
 
import os

directory = 'c:/'

var1 = os.listdir(directory)

for item in var1:
    print(item)