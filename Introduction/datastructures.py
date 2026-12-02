#Datastructures: used to store multiple data at a time
#list,tuple, set, dictionary
#MUTABLE Datatype: means changes can be made: list, set, dictionary
#IMMUTABLE Datatypes: tuple, Int, string1, Boolean, float: changes cannot br made for a 10 value in integer
import keyword

#list - Mutable, ordered, indexing, Slicing, duplicates allowed
x=[10,1.2,True,"Hello", "Hello", [100,200]]#like a bag having pen, paper and a bag
print(type(x))
print(x[0])
print(x[1])
print(x[2])
print(x[-1])
print(x[-2])
#Slicing means cuting a few values of list and making a new list
y=x[1:4]# 1:4 provides values in positions 1,2,3 and 4th position or outer limit will be excluded
print(y)
print(len(x))
x.append(False)# at a time only one value can be added
print(x)
x.append(1)
print(x)
print(x.count(10))
print(x.index("Hello"))# to get the first index position of an element
x.remove(True)#to remove the first pccurence in the list
print(x.append("check"))# this wont return anything as append wont return anything, and will return none
print(x)#this will print the updated list
#How to input a string1 from user
#Name=input("Enter your first name: ")
# LastName=input("Enter your last name: ")
# Location=input("Enter your location: ")
# print(f"I am {Name}{LastName} and I am from {Location}")
# print("I am" + Name + LastName + "I m from" + Location)
#How to input an integer from user
# Age=int(input("Enter your age"))
# Height=float(input("Enter your height"))
# print(Age,Height)
Myage= 25
Age=str(Myage)
# print(type(Age))


#Tuple
Student= (10, False, 15.5, "Hello", [1,2,3], (4,5,6), False)
print(Student)
print(type(Student))
print(Student[0])
print(Student.count("Hello"))
print(Student.index(False))
Student=list(Student)
Student.append("temp")
print(Student)
Student=tuple(Student)
print(Student)
Fruits=("Apple","Orange","Banana","Grapes","Pineapple" )# Packing of tuple
a,b,*c=Fruits
print(a)
print(b)
print(c)
print(Fruits)

#Dictionary: named index data type in python
Teacher = {"Name": "Pinku", "Age": 25, "Isteacher": True} #name , Age are keys and Pinku and 25 are the values stored in the key
print(Teacher)
print(type(Teacher))
print(Teacher["Age"])
Teacher["Subject"]= "Maths"
print(Teacher)
Teacher.pop("Age")# to remove
print(Teacher)
x=Teacher.get("Age")# To check
print(x)
print(Teacher.keys())# returns as list
print(Teacher.values())# returns as list
print(Teacher.items())# returns as tuple of items inside a list

#Set- unordered, no duplications allowed,no indexing,no slicing
x={1}
print(type(x))
y=set()
print(type(y))
#Inorder to create an empty set, the preferred method is set().
# Incase of providing {}, atleast one value should be provided
x={1,2,5.5,True,"Hello","Hello",0, False}
print(x)
print(type(x))
x=[1,2,3]
print(x)
print(type(x))

Teacher = {"Name": "Pinku", "Age": 25, "Isteacher": True} #name , Age are keys and Pinku and 25 are the values stored in the key
print(Teacher)
print(type(Teacher))
print(Teacher["Age"])
Teacher["Subject"]= "Maths"
print(Teacher)
Teacher.pop("Age")# to remove
print(Teacher)
x=Teacher.get("Age")# To check if any age value to x
print(x) # will return none as no age will be in age
print(Teacher.keys())# returns as list
print(Teacher.values())# returns as list
print(Teacher.items())# returns as tuple of items inside a list
