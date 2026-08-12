a=int(input("Enter the number of elements:"))
s=()
for i in range(a):
    n=int(input("Enter the first element:"))
    x=int(input("Enter the second element:"))
    s=s+((n,x),)
print("original tuple",s)
m=tuple(sorted(s,key=lambda y:y[1]))
print("sorted tuple",m)