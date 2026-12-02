#While loop in python repeatedly executesa block of code as long as the specified condition remains True
#Iterate first 10 natural numbers
'''x=1# for while loop we need to initialise the variable
while x<=10:
    print(x)
    x+=1

for i in range(1,11,1):
    print(i)
#Iterate first 10 natural numbers and print all even numbers
x=1
while x<=10:
    if x%2==0:
        print(x)
    x+=1'''
#Ask the user to enter a password  until they type "admin" and once they get it right, print "Welcome" and stop the program
'''while True:
    password = input("Enter the password: ")
    if password == "admin":
        print("Welcome Admin")
        break
    else:
        print("Wrong password, try again ")'''
#Iterate the first 10 natural numbers in reverse order
for i in range(10,0,-1):
    print(i)

x=10
while x>=1:
    print(x)
    x-=1
#Method 2:
x=10
while x<=1:
 if x==1: # output should be 10,9,8,7..1
    break