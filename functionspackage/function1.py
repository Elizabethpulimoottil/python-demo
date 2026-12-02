# from functionspackage.functions import multiply # importing a function from a file in a package
# multiply(2,3)
from functionspackage import functions
functions.multiply(2,3)# calling needs file name to be specified if we import the file directly.
if __name__ == '__main__':
 print(functions.multiply(2,3))
