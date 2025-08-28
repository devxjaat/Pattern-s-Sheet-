# *       *   
# **     **
# ***   ***
# **** ****
# *********


n=int(input("Enter the Number :"))
for i in range (1,n+1):
    for j in range (n+i+1):
        print("*",end="")     #for 1 triangle 
    for j in range (2*n-2*i):
        print(" ",end="")     # for spacing in triangle
    for j in range(n+i+1):   # for right side triangle 
        print("*",end="")
    print()

