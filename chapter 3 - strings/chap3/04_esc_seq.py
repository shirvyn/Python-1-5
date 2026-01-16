#  Escape sequence characters basically allows you to enter invisibe action inside a string like a new line, tab or quote mark
#  \n --> new line
#  \t --> new tab
#  \' --> single quote 
#  \'' --> double quote


a = "This is python" \
"this is string"
print(a)

print('\n')

#assign the string to variable b and break the line after the first sentence
b = "This is python \n"    
"This is a string"
print(b)

#assign the string to 'c' and add tab space after the first sentence
c = 'This is tab space. \t Yeah this is what tab space is'
print(c)

print('\n') # break this line in the output

d = 'Another example of tab space \n \n' \
'\t YEAH this is what im saying\n'
print(d)



#quote mark escape sequence

e = " He said \''hi\'' to you bro \n"  # add a double quote mark in 'hi' and assign this string to 'e'
print(e)                               # display the string in e
print("Why didnt you \''hi\'' him back?")  # add a double quote mark in 'hi' and display this string
