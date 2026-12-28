#while

v=0
while v<=12:
    x=0
    while x<v:
        print("yes",end="-")
        x=x+1
    print("")
    v+=1
   
cond="ih"
i=1
while cond :
    if i%2!=0:
        i=i + 1
        continue
    print(f"ttry{i}")
    i=i+1
    if i>10:
        break
print(" i gave up!")

pin=123
tr=0
while tr<3:
    ipin=input(f"pi trail{tr}")
    tr=tr+1
    if ipin==pin:
        print("yes")
        break
    else:
        print("in correct")
