#for
for i in range(1,11): 
    print(i,end="  ") 

bag=["red","green","blue"]
for ball in bag:
    print(bag)


for i in range (2,11,2):
    print(i,end=" ")
    print("\n")

 
l=[1,23,456]#imp
for index, num in enumerate(l):#unpacking
    print(f"{num}is in {index}th index")

m=[1,23,45,3]
for num in m:
    print(num)
    if num==45:
        break
else:
    print("all print")

d = {"name":"ron","age":3,"income":34}
print(d.items())
for key,value in d.items():#d.items convert dic into items
    print(key,"  ",value)
    print("\n")


for i in range (1,11):
    print(f"2x{i}={2*i}")

for i in range(2048):
    for j in range(1,11):
        print(f"{i}x{j}={j*i}")
        print(i,j)

for i in range(2,11):
    for j in range(1,11):
        print(f"{i}x{j}={j*i}")
        print(i,j)
