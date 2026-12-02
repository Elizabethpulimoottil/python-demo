#print(x) - name error as x is not defined - known error

#age= int(input("Enter your age"))
#print(age) - enter the age as a alphabet: value error as input value was not an integer

##File not found error
'''file= open("Data.txt","r")
file.close() #FileNotFoundError: [Errno 2] No such file or directory: 'Data.txt' '''

##Syntax error
'''def show()
    print("Hello")'''

##Exception - Exception is an error that occurs at run time, if not handled  will interrupt the overall program execution.
##Exception can be handled using five keywords - try, except, else, finally, raise
# try - contains code that might produce an exception.
#except - handles the exception
#else - execute if no exception occurs
#finally - execute whether an exception occurs or not
#raise - to manually provide custom exception

try :
    age = int(input("Enter your age: "))
    if age < 18 :
        raise Exception("Your age is too young")
except ValueError:
    print("Please enter an integer")
except Exception as e:
    print("Error", e)
else :
    print(f"the age of client is {age}")
finally:
    print("The end of program")
## the above code check for excepts first , if all clear it will execute else code and run program.



