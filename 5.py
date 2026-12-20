#tuple unchanged and sets unique(one element is counted only once)

gen=("male","fremale","other","male",(1,2,3))
print(gen)
print(type(gen))
print(len(gen))
print(gen[0])
print(gen.count("male"))
# gen[0]="man"
gen1=("man","women")
print(gen+gen1)
s={12,3,45}
s2=set((1,8,0))
print(s)
print(type(s2))
s3=list((1,23,4))
print(type(s3))
s1={1,2,3,4}
s4={5,6,3,0}
print(s1|s4)#union
print(s1&s4)#intersection
print(s1-s4)#minute
s.add(5)
s.remove(3)
print(s)