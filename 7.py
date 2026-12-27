#if 
x=122
if x%2==0:
    print("yes")
else:
    print("x is odd")


s=input("\ncolor")
if s=="green":
    print("go")
elif s=="orange":
    print("wait")
elif s=="red":
    print("stop")
else:
    print("no ava\n")


a=int(input("enter"))#attendence
frnd=input("tr")
if a>75 or frnd==True:
    print("can")
else:
    print("no")

age=int(input("age"))
gen=input("gen")
if gen=="female":
    print("free")
else:
    if age<5:
        print("free")
    elif age>60:
        print("discount")
    else:
        print("full")
