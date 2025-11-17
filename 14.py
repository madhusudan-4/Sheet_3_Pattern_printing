# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 

num=int(input("enter number: "))
value=1
for i in range(num):
    for j in range(i):
        print(value ,end=" ")
        value = value+1
    print()
