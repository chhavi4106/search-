#linear search

'''
arr=[]
n=int(input("enter no. of elements you want to enter: "))

for i in range(n):
    element=int(input("enter elements: "))
    arr.append(element)
print(arr)

key=int(input("element you want to find: "))

found=False
for i in arr:
    if i==key:
        found=True
        break

if found:
    print("found")
else:
    print("not found")
'''    
        



#binary search

arr=[]
n=int(input("enter no. of elements you want to enter: "))

for i in range(n):
    element=int(input("enter elements: "))
    arr.append(element)
print(arr)

arr.sort()
print("Sorted array:", arr)

low=0
high=n-1

key=int(input("element you want to find: "))
found=False
while (low<=high):
    mid=(low+high)//2
    if arr[mid]==key:
        found=True
        break
    elif arr[mid]<key:
        low=mid+1
    elif arr[mid]>key:
        high=mid-1
        
if found:
    print("found")
else:
    print("not found")
    





































































