import numpy as np
c = np.array([22,25,28,24,26])
print(c)
f = c*1.8+32
print(f)
avg = sum(f)/len(f)
print(avg)
#student marks
    
a = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print(a.min())
print(a.max())
print(a.shape)
print(a.size)
print(max(a)-min(a))
#sum 
 
d = np.arange(1,50001)
print(d)
print(d.sum())
for i in range(1,50001):
    print(i)
total = 0
for i in range(1,50001):
    total+=i
    print(total)
    # time faster
    time1 = float(input("enter time taken by python:"))
    print(time1)
    time2=float(input("enter time taken by numpy:"))
    print(time2)
    print("numpy is", time1/time2, "x faster")


   
    
