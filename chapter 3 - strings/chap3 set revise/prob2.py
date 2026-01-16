# Write a program to fill in a letter template given below with name and date.
# letter = ''' <|name|>
# You are selected!
# <|date|> '''

letter = '''<|name|> ,
        You are selected!
            <|date|>'''

a = input('Enter your name: ')
date = input('Enter today\'s date: ')


str1 = letter.replace(f'<|name|>',a).replace(f'<|date|>',date)
print(str1)
