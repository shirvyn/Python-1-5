1#len() ---> returns the length of the string

print('---len()---')  # len() heading
a = 'SHIRSHAK'       #assigns the string to variable a
print(a)             #prints the string in variable a
print(len(a))        # calulates the number of character in the string and displays the output


2# strip() ----> removes spaces from both ends

print('---strip()---')  #strip() heading 
b = '    hi    '        # assigns the string to variable b
print(b)                # prints the string in variable b
print(b.strip())        # Removes the spaces from both ends of the string in b and then displays output


3# .lower() ----> converts string to lowercase

print('--- .lower() ---')         # .lower() heading
c = 'SHIRshAK'                    #assigns the string to variable c
print(c)                          # prints the string in variable c
print('lowercase is:',c.lower())  # Converts the whole string to lowercase and displays the output


4# .upper() ---> converts string to uppercase

print('--- .upper() ---')  # .upper() heading
d = 'shirSHAk'             # assigns the string to variable d
print(d)                   # prints the string in variable d
var1 = d.upper()            # convert the string of variable d into uppercase and store it in variable var1
print('uppercase is:',var1) # display the output


5# .startswith() ---> checks if string starts with given text

print('--- .startswith() ---')              # .startswith() heading
e = 'HELLO, I am shyam'                     # assign the string in variable e
print(e)                                    # display the string in e
var2 = e.startswith('HELLO')                # Check if the string in e starts with 'HELLO' and then store the data in var2
print('The string starts with HELLO:',var2) # Display the output


6#.endswith() ---> check if string ends with given text

print('--- .endswith() ---')              #.endswith() heading
f = 'HELLO, this is hero'                 # assign the string in variable f
print(f)                                 # display the string in variable f
var3 = f.endswith('hero')                 # check if the string in f ends with 'hero' and store the data in var3
print('The string ends with "hero":', var3) #display the output


7# .title() ---> capitalizes first letter of each word

print('--- .title() ---')                       #.title() heading
g = 'my name'                                   # assigns the string to variable g
print(g)                                        # prints the string in g
print('"my name".title() results in:',g.title()) #capitalize the first letter of each word and then display the output


8# .capitalize() ---> capitalizes the first letter

print('--- .capitalize() ---')                                        # .capitalize() heading
h = 'i am mr. incredible'                                             #assigns the string to variable h
print(h)                                                              #prints the string in h
print('"i am mr. incredible".capitalize() results in:',h.capitalize()) # capitalize the firest letter then display the output


#9 .count() ----> counts the total number of occurence of selected character

print('--- .count() ---')
i = 'Apple' # assigns the string "Apple" to variable i
print(i)  # Print the variable i
print('The number of occurence of the character "p" in Apple is:', i.count("p")) # computes the number of occurence of letter p in the word "Apple" and displays the output


#10 .replace() -----> replaces the old word to new word in the entire string

print('--- .replace() ---')   # .replace() heading
j = 'I am a super good guy' # assigns the string to variable j
print(j)                    # display the string in j
var4 = j.replace('good','bad') #replaces the old word with new word in the string and stores the data in var4
print("'I am a super good guy'.replace('good','bad') results in:",var4) # displays the final output






