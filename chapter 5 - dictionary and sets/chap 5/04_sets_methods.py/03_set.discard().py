#  set.discard()-->

a = {1,2,3,4,5}  #create a set

a.discard(4)   #discard 4 from the set

print(a) # display the updated set

a.discard(9)  #discard 9 form the set; 9 doesn't even exist but discard displays no error
print(a)

