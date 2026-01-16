# Write a code to accept the marks of 6 students and display them in a sorted manner

marks = []

std1 = input('Enter the mark of std1: ')
marks.append(std1)


std2 = input('Enter the mark of std1: ')
marks.append(std2)


std3 = input('Enter the mark of std1: ')
marks.append(std3)


std4 = input('Enter the mark of std1: ')
marks.append(std4)


std5 = input('Enter the mark of std1: ')
marks.append(std5)


std6 = input('Enter the mark of std1: ')
marks.append(std6)

print(marks) # unsorted list

marks.sort() # sort the list 
print(marks) # print the sorted list

'''This program has a flaw and that is: The input is taken as a string and when comparing it calculates like -> 90>100 because 
9 > 1 in text '''


