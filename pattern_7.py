n=int(input("enter the no:"))
for i in range(1,n+1):
    for j in range(0,n-i):
        print("_",end="")
    for k in range (i):
        print("*",end="")
    print()

# ____*
# ___**
# __***
# _****
# *****