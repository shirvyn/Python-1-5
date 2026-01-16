#  Can we have 18(int) and 18(str) in a set?

a = {18,'18',9,9} # create a set
print(a)

# Yes we can have 18(int) and 18(str) in a set because these two are completely different elements 

s = {1,1.0}
print(s)
k = {1.0,1}
print(k)


# Hence, a set doesnot removes the str with same numbers 
# but removes the int or float with same numbers depending on which comes after
