n = int(input("enter the no:"))
for i in range(n):  
    print("*", end=" ")               
    for j in range(n - i, 0, -1):     
        print("_", end=" ")
    print("*")                       


# * _ _ _ _ _ *
# * _ _ _ _ *
# * _ _ _ *
# * _ _ *
# * _ *