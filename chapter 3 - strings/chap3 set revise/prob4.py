# replace the double space from problem 3 with single space

str1 = 'Hello, this  is  python'
print(str1)
print('\n')


print('If the output is greater than 0 then there exists double space in the string')
print('\n')


count = str1.count('  ')
print('The number of double space in the string is:',count)
print('\n')

correction = str1.replace('  ',' ')
print('The corrected string is:', correction)





