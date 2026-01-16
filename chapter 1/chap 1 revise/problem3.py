# use module to program a specific thing 
# I want to write a program which converts text to speech 
# A module called pyttsx3 is used to convert text to speech in pythobn
#  first step is to install the module using pip
#  "pip install xxxxx"

import pyttsx3

var1 = pyttsx3.init()
voices =  var1.getProperty('voices')
var1.setProperty('voice',voices[1].id)
var1.say('kaaanccchan')
var1.runAndWait()
