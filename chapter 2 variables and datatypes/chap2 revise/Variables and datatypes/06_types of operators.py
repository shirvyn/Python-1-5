# A. arithmetic operators (+, -, *, /)
# Arithmetic operators are used to perform arithmetic operations such as addition, subtraction, multiplication and division

var1 = 77
var2 = 88
var3 = var1 * var2 #multiply the variable var1 and var2
print(var3)

# B. Assignment operators (=, <, <=, >, >=)
'''Used to assign value to the variable or identifier'''

a = 4 # assign the value 4 to variable 'a'

b = 3 # assign the value 3 to variable 'b'

b += 5 # increment the value of b by 5 and then assign that value to b
print(b)

c = 5
c *= 2 # multiply the value of c by 5 and then assign the final value to c
print(c)

# C. Comparision operator (==, >, <, <=, >=) -----> The output of comparision operator is always a boolean datatype
'''Used to compare the values of variables'''

var_a =  4 > 3    #output: True
print(var_a)

var_b = 5==4
print(var_b)   #output: false

var_c = 5!=4 
print(var_c)

# D. Logical operators (and, or, not)
''' Logical operators are used when decision has to be made based on multiple conditions'''

# Truth table of AND operator 1 * 0 = 0

print('True AND True is', True and True)
print('False AND True is',False and True)
print('True AND False is',True and False)
print('False AND False is', False and False)

# Truth table of OR operator -------> 1 + 0 = 1 
print()
print('True OR True is:', True or True )
print('False OR True is:', False or False)
print('True OR False is:', True or False)
print('False OR False is:', False or False)
