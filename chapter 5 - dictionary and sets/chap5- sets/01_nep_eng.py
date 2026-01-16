#Write a program to create a dictionary Of nepali words with values as their English
# translation. Provide user with an option to look it up!

words = {
   'ghar':'house' ,
   'falfull':'fruits',
   'kitab' : 'book',
   'paani' : 'water',
   'Vidhyalaya' : 'School'
}  # create dictionary

print('The available words are: \n ghar\t falfull\t kitab\t paani\t Vidhyalaya') # print

a = input('Enter the sabda you want to translate into english: \n') # ask the user to input the word
print(f'The english translation of {a} is:', words[a])  
# Insert the entered word in the sentence using f string and connect the dictionary value to the sentence then print it




