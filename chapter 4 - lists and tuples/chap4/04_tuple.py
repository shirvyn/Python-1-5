# TUPLE is immutable just like string, which means the original tuple stored in a variable cannot be changed in any situation
# TUPLE is a datatype similar to LIST, the only twist is that TUPLE is IMMUTABLE and LIST is MUTABLE

a = (1,1,1,2, 3, 4, 5,1, 1, 1) # assign Tuple
b = a.count(1) # count the number of occurence of 1 in a
print(b)

tup1 = ("apple", "banana", "orange", "guava")
print(tup1.index("orange")) # find the index of first occurence of "orange" in tup1


# Concatenation of TUPLES

tuple1 = ('BAT')
tuple2 = ('MAN')
print('lets go watch', tuple1 + tuple2) # Concatenate tuple1 and tuple2 and display the output

var1 = (1, 2)
var2 = (3, 4)
print(var1 + var2)

varx = (9, 2, 7)
xxx = list(varx)
xxx.append(4)
print(xxx)


# Membership of TUPLES
yyy = ('red', 'green', 'blue')
z = 'green' in yyy  # check if there's element 'green' in yyy
print(z)  #True

var59 = ('Rohan', 'Raju', 'Hitesh', 'Laure', 'BUGHA')
print('BUGHA' in var59) # check if there's element 'BUGHA' in var59 and display
# true

var44 = ('zoro','lufff','sanji')
print('Ussop' in var44) #check if there is element 'Ussop' in tuple var44
# False because no element






