#num = int(input("Enter the Number :"))
#for i in range (1,num+1):
 #   for j in range (1,num+1):
  #      print("*", end="")
# print()    

#-----------------------------------------------------------------
# num =int(input("Enter the number :"))
# for i in range (1,num+1):
#     for j in range (i):
#         print("*",end="")
#     print()   
#-----------------------------------------------------------------
num =int(input("Enter the number :"))
for i in range (num,0,-1):
    for j in range (i):
        print("*",end="")
    print()

   