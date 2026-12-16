import re
text = " I am feom 12345 ava batch 45 to 6"
var1=re.findall("[0-9]",text)
var=re.findall("[a-z]",text)
print(var1)
print(var)
