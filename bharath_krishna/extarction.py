n=int(input("enter a number:"))
number=[]
for i in range(n):
    num=int(input(f"enter  the element {i+1}:"))
    number.append(num)
    even_number=[]
    odd_number=[]
for num in number:
    if num%2==0:
        even_number.append(num)
    else:
        odd_number.append(num)
print("original number:",number)
print("even number:",even_number)
print("odd number:",odd_number)
