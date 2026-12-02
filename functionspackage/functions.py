# #Functions are block of reusable code that performs a specific task
# #It helps to organise programs into smaller manageable pieces.
# #It prevent code redundancies
# # def function_name(parameters):#definition or declaration  function name in lower case, and words separated by _
# #     # Block of code
# #     pass
# # function_name()# calling a function- function will be executed only when its called and not whee its defined
# #Non parameterized function
# def greeting():
#     print("Hello")
# greeting()# greeting function is executed here
# greeting()
# greeting()
# #Non parameterized function
# # def greet(name,age): # parameter is given
# #     print(f"Hello {name},{age}")
# # greet("Noble", 12) # argument is passed through invocation and received through parameters
# # greet("Joseph", 22)#outputs Hello Joseph
# # name is the parameter and values are arguments
# #Default parameters
# def student(name,age,class_name="Grade 4", school_name = "abc"):
#     print(name," ",age," ",class_name, " ",school_name)
# student("Pinku", 8)
# student("Emil", 10, "Grade 5")
# #return statement
# def addition(a,b):
#     print(a+b)
#     c=a+b
#     return c
# #print(addition(5,6))#a and b has only local scope. c will be returned here
# output= (addition(5,6)) # the output fetches the value from the function and can be used outside the function
# print(output)
# #Arbitary arguments(*Args)- number of arguments may diff
# # def survey_results(*data):
# #     print(data)# this can only collect data, not name the values like name, age
# # survey_results("Pinku",30)
# # survey_results("Emil", 10, "Kerala")
# #Arbitary Keyword argument(**kwargs): Used when user gives diff types of data, this is used to refer with key value
# def survey_results(**data):
#     print(data)# this displays all data with keyvalues
#     # print(data["Username"])this displays all data with keyvalues of Username
# survey_results(Username= "Pinku123", Password = "Pinku@123")
# survey_results(Name = "Emil", Location = "Kerala")
#Anonymous Functions or Lamba Functions
#Syntax: lambda parameters: expression
total=lambda a,b:a+b
print(total(5,6))
x=total(10,15)
print(x)
#Using a lambda function , find the cube of any number and square of a number
cube = lambda x:( x**3, x**2)
print (cube(5))#no need of def keyword, function name, explicit return statement
result = lambda x: (x**3, x**2)
cube,square=result(5)
print (cube)
print(square)# no need of def keyword, function name, explicit return statement
def multiply(a,b):
 print (a*b)
if __name__ == '__main__':
 print(multiply(2,3))


