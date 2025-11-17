# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 

num=int(input("enter number: "))
for i in range(num+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()