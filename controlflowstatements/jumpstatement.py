#jump statements are break and continue
#Iterate first 10 natural numbers and immediately terminate at the value 6
for i in range (1,11):
    if i == 6:
        break # stops and breaks the iteration
    else:
        print(i)
for i in range (1,11):
    if i == 6:
        continue# skips the iteration when i =6, and then start the next iteration
    else:
        print(i)
for i in range (1,11):
     pass    # pass is used for declaration of loop only. pass acts as none code just to keep the loop but if any code written it will be executed even if there is pass
