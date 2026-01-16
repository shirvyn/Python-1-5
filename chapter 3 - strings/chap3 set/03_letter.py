# Write a code to fill in a letter template with name and date

letter = ' <name>\n\t You are selected!\n<date>'
a = letter.replace('<name>','Shirshak').replace('<date>','november')
print(a)