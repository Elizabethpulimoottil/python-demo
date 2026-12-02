#Conditional statements are also known as decision making statements
'''Age=int(input("Enter Age:"))
Gender=input("Enter Gender:").lower()
if Age>=18 and Gender=="male":# == means both value and case should be equal on both sides
    print("Adult")
else:
    print("Minor")'''
#Write a python program to identify the grade of students based on marks
'''mark=int(input("Enter the Marks"))
if mark >=90 and mark<=100:
    print("Grade A+")
elif mark>=80 and mark<=90:
    print("Grade A")
elif mark>=70 and mark<=80:
    print("Grade B+")
else:
    print("Failed") '''
#input a number from user and check whether it is positive, negative or 0
number=int(input("Enter Number:"))
if number>0:
    print(f"{number} is Positive")
elif number == 0:
    print(f"{number} is Zero")
else:
    print(f"{number} is Negative")
