#operators
print("\n 1.")
a=10
a +=100#a=a+100
print(a)

print("\n3.")
a=10
b=20
print(a==b)
print(a>b)
print(a<b)
print(a!=b)

#logical
print(True and True)
print(True and False)
print(False and False)

print(True or False)
print(True or True)
print(False or False)

print(not(True))

print(1>2 or 2<1)
print(1>2 and 2<1)

#membership
s="rahul"
d="spiddy"
print(("a"in s))
print(("c"in s))and(("r"in d))
print(("c"in s))or(("r"in d))
print(not("a"in s))

#bitwise operator 1=01 2=10 3=11 4=100
# 1&0=0 1&1=1
# 1&1=1 1&0=1
a=5
b=3
print(a&b)#and bitwise
print(a|b)#or ""
print(a^b)#xor ""
print(~a)#not ""
print(a<<1)#left shift
print(a>>1)#right shift