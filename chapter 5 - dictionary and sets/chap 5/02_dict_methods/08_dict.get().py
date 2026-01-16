#  dict.get() ---> returns the value of key

apple = {
    'color' : 'Red',
    'size' : 'medium',
    'taste' : 'sweet'
}

print(apple.get('color')) # returns the value of key

print(apple.get('shape')) # key doesnot exist so returns none without any error
print(type(apple.get('shape'))) # NONETYPE

print(apple['shape']) # returns KeyError



