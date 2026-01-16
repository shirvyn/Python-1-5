# use a module for a specific purpose
# I want to convert text into speech using pyttsx3 module

import pyttsx3
var1 = pyttsx3.init()   #object creation

# voice
voice = var1.getProperty('voices')  #getting details of current voice
var1.setProperty('voice',voice[0].id) #changes voice

var1.say(' kaaavreeelii samddhhi k cha khhhaabbar')
var1.runAndWait()