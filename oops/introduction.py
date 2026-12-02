#Object oriented programming is a programming paradigm or approach in which we organise and maintain code using classes and objects.
#Instead of writing all codes as separate functions we combine related data and functions into a single unit called as class.
#Reusable, organised, maintainable, data access control, security, and easy to extend and modify.
#Class : Its a blue print or template used to create objects.
#Object: Object is an instance of a class, which can make use of all data and functions declared inside the class.
#Attributes: Variables that represent the properties(raw data) of an object.
#Methods: Functions defined inside a class that represent the behaviour of an object.
#In a car management system:
#Attributes - Brand, model, colours, fuel capacity, speed
#Methods - start, stop, accelerate, brake etc
#Class - Car design
#Object - Toyota, honda,Kia
class CarDesign:
    Brand = 'Mercedes'
    Color = 'Black'
    def start(self):
        print("vehicle started")
c1= CarDesign()
print(c1.Brand) # will print Mercedes
c2= CarDesign()
print(c2.Color)
c2.fuel= "Petrol"
print(c2.fuel)
#Here the attribute fuel is accessible only through the object c2 even though attribute is added to the class.
c1.start()
c2.start()
#self represents current object, using which the method is actually called.
class CarDesign1:
    def __init__(self,brand,color,fuel,speed):
        self.brand=brand#instance variables
        self.color=color
        self.fuel=fuel
        self.speed=speed
    def showdetails(self):
        print(f"{self.brand} - {self.color} - {self.fuel} - {self.speed}")
C1 = CarDesign1("Mercedes","Black", "Diesel", 200)# constructor gets called.self.brand,colours gets saved.
C2 = CarDesign1("Toyota","White", "Petrol", 180)#data gets stored
C1.showdetails()# accessed only when called
C2.showdetails()
#Create a class employee with 3 objects, and having attributes name, salary and ID.methods- show details, greeting message(eg: welcome pinku)
class Employee:
    def __init__(self,name,salary,ID):
        self.name=name#instance variables
        self.salary=salary
        self.ID=ID
    def showdetails(self):
        print(f"{self.name} - {self.salary} - {self.ID}")
    def greetings(self, reason="Bonus"):
        print(f"Welcome {self.name} for {reason}")
E1 = Employee("Pinku","50K", "123")
E2= Employee("Emil","60K", "111")
E3= Employee("Leo", "70K", "124")
E1.showdetails()
E2.showdetails()
E3.showdetails()
E1.greetings("Increment")
E2.greetings()
E3.greetings()
#There are four fillers in Oops - Inheritance, Encapsulation, Polymorphism, Abstraction.
#Inheritance: One class can acquire the properties and methods of another class, thus avoiding redundancies.
class Developer(Employee): # Developer class is a child class of Employee
    def tasks(self):
        print("Development")
Dev = Developer("Jain",75000, "145" )
Dev.showdetails()
Dev.greetings()
Dev.tasks()
#Here there is only one parent class and one child class, thus a single inheritance is performed.
#Multiple Inheritance - More than 1 parent class and single child class
'''class Parent1:
    skill = "Teaching"
class Parent2:
    interest = "swimming"
class Child(Parent1,Parent2):
    pass
F1 = Child()
print(F1.skill)
print(F1.interest)'''

#Multilevel inheritance
'''class Parent:
    skill = "Teaching"
class Intermediate(Parent):
    interest = "swimming"
class Child(Intermediate):
    pass
F1 = Child()
print(F1.skill)
print(F1.interest)'''

#Hierarchichal inheritance: Multiple child classes inherit from the same parent class.
#Hybrid Inheritance: Customised inheritance where combination of two or more inheritance are utilised.
#Polymorphism - It allows the same method name to behave differently depending on the object or data it works with.
class Calculation:
    def result(self,a,b):
        print(a+b)
class Output(Calculation):
    def result(self,a,b):
        super().result(a,b)#this will tell to execute the method result in class parent class immediately and return back.
        print(a*b)
cal1 = Calculation()
#cal1.result(2,3)
Cal2 = Output()
Cal2.result(4,5)
#Here the method result is present in both classes and they perform different tasks.But when the child class object invokes the method(result), it overides the parent class method. This is called method overiding.

##Encapsulation - It means wrapping data and methods together inside a single class and restricting direct access to the data. Thus ultimately data protection and security is achieved.
#Security can bne ensured using access modifiers (public(everyone can access), protected(short list access), private(more selected users))
class Student:
    def __init__(self):
        self.name="Pinku"# the variable is public , can be accessed and modified both inside and outside the class.
s1 = Student()
print(s1.name) # accessed outside the class
s1.name = "Emil" # modified outside the class
print(s1.name)
##Protected variable:
class Teacher:
    def __init__(self):
        self._salary= 50000 # the variable salary is protected means it is intended for internal use with the class and its subclasses.
t1 = Teacher()
print(t1._salary)
t1._salary = 10000
print(t1._salary)#still be able to update using object of the same class or subclass.

##Private variable: Declared using "__". cannot access the variable directly. Can be used only through a public method.
class Employee:
    def __init__(self):
        self.__empID= 123
    def getempid(self):
        print(self.__empID)
E1=Employee()
# print(E1.__empID) # cannot be accessed directly, will give error. can be accessed only via a method in the class
E1.getempid()
##Real world examples - Balance enquiry, Deposit, Withdrawal in bank account can be performed by authorised customer(account holder) only.
##Here getemplid method is a getter method to fetch the private data

##Abstraction- It means hiding the internal implementation details and showing only the essential features to the user.
## eg in an ATM Machine user can see only the basic essential fields.
## TO achieve abstraction in python, we require Abstract class, Abstract methods, abs module, ABC class and @abstractmethod decorator.

