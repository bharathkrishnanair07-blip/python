m=int(input("enter a number(m):"))
n=int(input("enter a number(n):"))
set_square={i*i for i in range(m,n+1) if i%2==0}
print(set_square)