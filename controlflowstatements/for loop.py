#There are two control flow statements(looping statements) in python: for and while
#They are used to execute a block of code repeatedly
#for loop - Used to iterate over a sequence of iterables(string1,list,tuple,dictionary,range of numbers
# Used if the number of iterations are known
#Iteration in a list
x=[1,2,5,6,8,11]
'''for item in iterable:
    block of code'''
for i in x:
    print(i) # in case of for loop, number o iteration is equal to the length of iterable
#Iterate the list and print only even numbers
for i in x:
    if i%2==0:
        print(i)
#Iterate the list and get all odd numbers in another list
odd=[]
even=[]
for i in x:
    if i%2!=0:
        odd.append(i)
    else:
        even.append(i)
print(odd)
print(even)
#Iteration of range of numbers
# Iterate first 10 natural numbers 1,2,..10
for i in range(10): # in case of single number, always starts at 0 and final value gets excluded
    print (i)
for i in range(1,11,1):# (starting value, ending value+1, step)
    print(i)
#Iterate first 20 natural numbers and get all odd numbers
for i in range(1,21,2):
    print(i,end=" ")
print()#to print blank line
x="Hello dear python"
# 1.expected output is to iterate words one by one
print("\nAssignment 1")
for i in x:
    if i != " ":
        print(i, end= "")
    else:
        print()
#2. Write a python program to find the sum of first 10 natural numbers, exp output is 55
print
print("\n\nAssignment 2")
output = 0
for i in range(11):
    output+=i
print(f" output = {output} ")

#3.Write a python program to find the factorial of a number, input is 5 and output is 120
print("\nAssignment 3")
output = 1
for i in range(1,6):
    output= output*i
print(f" output = {output} ")
