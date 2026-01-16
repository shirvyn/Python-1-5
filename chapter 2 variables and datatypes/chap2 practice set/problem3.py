# check the type of variable assigned using the input() function

a = input('Enter what ever') #The input function takes input as a string even if the input is a number

print(type(a))

b = int(a) # type casting the string input into an integer if possible
t=type(b)
print(t)
