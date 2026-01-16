#  String slicing is basically extracting some part of an original string without changing the original one
#  String slicing teaches us DATA RESPECT i.e use data wisely without harming its source

# String slicing Syntax: string[start:end:step]

# example

a = 'SHIRSHAK' # assigns the string 'SHIRSHAK' to a
b = a[:4] #start from index 0 all the way till 4 (excluding 4)
print(b)

str1 ='RAM SHAM SITA HARRI'
a = str1[4:13] #start from index 4 all the way till 13(exclude 13)
print(a)

# odd numbers from 0 to 9
str2 = "0 1 2 3 4 5 6 7 8 9 10"
c = str2[2::4] # start from index 2 all the way to full len and step up 4 characters
print(c)

str3 = 'PYTHON' #assigns the string to str3
print(str3[3]) # prints H

str4 = '123456789' #assigns the string to str4
var1 = str4[1:6:2] #start from index 1 all the way to index 6(excluding 6) and step up 2 index
print(var1) #prints 246


