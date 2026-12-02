#File handling:- It is the operation performed to interact with external files in safe and manageable way.
#Files which we can handle - txt,json file, excel
#txt file
'''file = open("data.txt", "r")# data.txt file is opened in the variable file in read mode.
content = file.read() #
print(content)
print(file)
file.close()'''

'''file = open("data.txt", "r")# data.txt file is opened in the variable file in read mode.
content = file.readlines() 
print(content)
file.close()'''
'''file = open("data.txt", "r")# data.txt file is opened in the variable file in read mode.
content = file.readline() #reads 1st line
content2 = file.readline()# reads 2nd line
print(content, content2)
file.close()'''
# In read mode, 3 methods can be performed. read,readlines,readline.

''''file1= open("data.txt", "w")
file1.write("Hello World")# write method always overwrites the content.
file1.close()
file2= open("data2.txt","w")
file2.write("Good Morning ")#write method can be used to write in an existing and a non existing file.
file2.close()'''

##Append mode
'''file3=open("data.txt","a")
file3.write("\n Welcome")
file3.close()'''

##In both write and append mode works for existing as well as non existing files.
##Create mode
'''file4=open("data4.txt","x")
file4.close()'''

##Opening file using with statement- It automatically closes file as soon as execution finish.
#with open("data.txt","r") as file:
 #   print(file.read())

##Json file handling
'''import json
file5= open("file.json","r")
content= json.load(file5)
print(content["name"])'''

##openpyxl - Its a python library used to read, write, and modify excel files.
##It handles complete excel automation in python from basic data manipulation to advanced formatting and managing massive data sets.
###pip install openpyxl in terminal 
import openpyxl
workbook= openpyxl.load_workbook("C:\\Users\\avupj\\Downloads\\Book2.xlsx")
sheet=workbook["Sheet1"]
'''print(sheet.cell(row=1,column=1).value)
print(sheet["A2"].value)'''

##Excel sheet iteration
##Row iteration
'''for row in sheet.iter_rows():
    for cell in row:
        print(cell.value)
for row in sheet.iter_rows(values_only=True):
    print(row)'''
for row in sheet.iter_rows(min_row=2,max_row=3,min_col=1, max_col=2):
    for cell in row:
        print(cell.value)


'''##Create a workbook and sheet
workbook2 = openpyxl.Workbook()
sheet2 = workbook2.active
sheet2.title = "stud1"
workbook2.save("C:\\Users\\avupj\\Downloads\\students.xlsx")'''

