#dictionary
mean = {
    "bat":"hit",
    "ball":"swing",
    "wicket":"bowled"
}
print(type(mean))
print(mean["bat"])
print(mean.get("keeper","not found"))
print(mean)
mean["fielder"]="catch"
print(mean)
mean["ball"]="spin"
x=mean.pop("bat")#can be stored
del mean["wicket"]#cannot be stored
print(mean)
print(x)
print(mean.keys())
print(mean.values())
print(mean.items())
pa ={
    "umpire":"desicion"
}
mean.update(pa)#join 2 dict
print(mean)
p = {
    "at":"sr",
    "s":12,
    "We":12.2,
    "er":True,
    (1):"fa",#keys can't use list in dict
    124:233,
    (12):[1,2,3]
}
print(p.keys())
print(p.values())
mean.update(p)
print(mean)
item2={
    "name":"milk",
    "we":1,
    "r":334
}
item1={
    "name":"tea",
    "we":12,
    "r":33
}
items=[item1,item2]#list of dict
print(items)
print(f"total weight:{item1["we"]+item2["we"]}")#learn f
