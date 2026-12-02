#Arithmatic Operators are +,-,*,/,//,%,**
'''a,b,c =20,5,3
print(a+b)
print(a-b)
print(a*b)
print(a/b) # normal division includes decimal
print(a//b) # floor division, only the integer value of quotient, no decimal value
print(a%b) # modular division: reminder
print(a**c) # exponential value or power value(base ** exponent)'''

#Comparison operators are >,<,>=,<=,==,!=
'''a,b,c =20,5,3
print(a>b)
print(a==b)
print(a!=b)'''
#Relational operators are +=,-=,*=
'''a,b,c=20,5,3
#a=a+b
a+=b #this is same as a=a+b
print(a)'''

#Logical operators are and,or,not
#and for all conditions to be satisfied
#or for one condition to be satisfied
#not: switch to opposite state
a,b,c =20,5,3
print(a>b and b<c and b ==c)
print(a>b or b<c or b ==c)
print(not a>b)

#Membership Operators- in, not in (Presence checked)
x=[1,2,"Hello",False]
print(2 in x)
print(2 not in x)
x="Hello"
print("H" in x)#check if H char in "Hello" as indexing is there

#Identity Operators- Is and Is not (Equality checked)
a,b=10,"10"
print(a is not b)
