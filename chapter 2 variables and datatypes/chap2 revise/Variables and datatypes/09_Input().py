#THE CONCEPT OF INPUT()

# This function allow us the take input from the user as a string

a = input('Enter your name:')
t = type(a)
print(a)
print(t)

#example:

a = input('Enter your first number:')
b = input('Enter you second number:')
print('Your first number is',a)
print('Your second number is',b)
# print('The sum of your number is', a + b ) -----> This line of code will not give your sum of the entered number due to concatenation
# You first have to convert the entered number into an integer because the input function will always receive a string value

# The correct code to find the sum of two numbers will be

a = int(input('Enter your first number:'))
b = int(input('Enter your second number:'))
print('The sum is:',a+b)