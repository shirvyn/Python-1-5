'''In simple words, dictionary in python is a mini-database that is stored in variable
which lets you store and quickly find values by giving each one its own
unique name(key)'''

'''The main concept is key-value'''


a = 'shirshak' #This is a variable

student = {
            'name' : 'Shirshak',    # stores the value 'Shirshak' in key labelled 'name'
            'age' : 18,             # store the value 18 in key labelled 'age'
            'grade' : '12th',       #store the value '12th' in key labelled '12th'
            'fav_hobbies' : ['working out','coding', 'sleeping', 'cleaning room', 'editing', 'Minecraft'] # store the list in the key labelled 'fav_hobbies'
}

print(student['name'])
print(student['fav_hobbies'])

print(type(student)) # classify and print the type of variable identified as student

marks = {
    'ram' : 80,
    'shyam' : 90,
    'radha' : 100
}
print(marks)
print(marks['radha'])




