# what will be the length of following set 
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20')

s = set()  # create an empty set
s.add(20)  # add 20 to the set
s.add(20.0) # add 20.0 to the set
s.add('20') # add 20(str) to the set
 
print(s)

print(len(s))

# Here the set stores only 20 and removes 20.0 because 20 comes before 20.0 
# '20' is a whole different character so it counts as a unique on
# Hence the code above has 2 characters