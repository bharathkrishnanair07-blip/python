n=int(input("enter number of list"))
my_list=[]
for i in range(n):
    element=int(input("enter element{i+1}"))
    my_list.append(element)
    unique_element=[]
    for item in my_list:
        if item not in unique_element:
            unique_element.append(item)
print(my_list)
print(unique_element)