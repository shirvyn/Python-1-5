# dict.copy() ---> make a shallow copy of the original dictionary

apple = {
    'color' : 'Red',
    'size' : 'medium',
    'taste' : 'sweet'
}

print(apple) # print the original dictionary

strawberry = apple.copy() # copy the original apple_dict in starwberry_dict

print(strawberry)