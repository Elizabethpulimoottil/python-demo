x="He*llo 12*3"
#Strings are immutable, means once the string1 is created, we cannot modify its individual characters directly
x.lower()# doesnt change the original string1
print(x.lower())
print(x.upper())
print(x.isupper())# checks only the characters in the string1, leave the numbers
print(x.swapcase())
print(x.split())# split separates the elements at white space by default
print(x.split("*"))#split separates the elements at *
print(x.count("l"))
print(x.replace("l","#"))# all l replaced by #
print(x.replace("l","#",1))# 1st l replaced by #
print(x.index("e"))
print(x.isdigit())# check if string1 completely consists of digits