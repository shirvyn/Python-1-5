# Write a code to fill in a letter template with name and date entered by the user

name = input('Enter your name: ')
name1 = name.capitalize()
date = input('Enter the date: ')
print('\n')



letter = f'''{name1},
      you are selected!
{date}'''

print(letter)
