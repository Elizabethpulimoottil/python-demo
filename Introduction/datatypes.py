# Basic datatypes in python- Integer, Boolean, String, Float
# Variable declaration
#Allowed characters (A-z,0-9 and _)
#Not Allowed - Cannot begin with a number, hyphen, special characters
x= 10
print(x)
x=20
print(x)
#y
#print(y)
print(x)
# In python variable declaration alone cannot be performed
#First value given is called initialisation or assigning
#next values storage are called reassigning
#Case sensitivity
X=30
print(X)
print(type(X))# type casting
#Dynamic typing- Python automatically identifies the datatype of values
height=155.5 # height is a variable as well as an identifier(meaningful name)
print(type(height))
is_student= True
is_student= False
print(type(is_student))
data='hello 123@!True'
print(type(data))
print(data)
data1=""
print(type(data1))
#multidata Assigning
a,b,c,d,e,f=10,20,30,"hello", 1.5,"10"
print(a==f)# check both value and case
#Keywords: reserved meaningful words in python. keywords not to be declared as variables
import keyword
print(keyword.kwlist)# here import keyword is to print the list of keyword

