a = ['shirshak', 9, 9.222, True]
print(a[0]) #print index 0 - 'shirshak'

print(a.pop(2)) # remove element at index 2 from the list and return its value
print(a)

print(a.insert(2,9.222)) #insert 9.222 at index 2

b = [1,7, 33, 8, 0, 99]
b.sort() # Sort the original list
print(b) # print the sorted list


c = ['shirshak', 'bainash', 'satyam', 'HERO', 'axata']
c.remove('HERO') # Remove the character 'HERO' from list
print(c)

c.append('HERO123') # append 'HERO123' at the end of the list
print(c) #display list

#note: when using list method, remember to first change the value of a list element and then print the list seperately.
# otherwise the output will be NONE










