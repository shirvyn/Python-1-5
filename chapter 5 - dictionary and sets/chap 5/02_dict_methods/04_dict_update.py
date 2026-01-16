# dict.update() ---> adds item in the dictionary

apple = {
    'color' : 'Red',
    'size' : 'medium',
    'taste' : 'sweet'
}

print(apple) # print the original dictionary
 
apple.update({'shape':'squarey'})  # add the key shape and its value squarey

print(apple) # print the updated dictionary