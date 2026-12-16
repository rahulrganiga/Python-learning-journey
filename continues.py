a="ddd"
d="ccc"
print("\n 1.")
full= a +" "+ d
print(full)

#2 string method
print("\n 2.")
c="Yes no "
print(c*10)
print(c.upper())
print(c.lower())
print(c.strip()*2)
print(c.replace("Yes no","no no"))
# search to find more string method
# to print multiline
print("\n 3.")
name='''rahul said "hello"
        spiddy said "hi"'''
print(name)
print(len(name))

print("\n4.")
n="rahul"
print(n[3])#index access
print(n[1:4])
print(n[:1])
print(n[1:])
print(n[-1])
print(n[1::3])
print(n[0:5:2])#[start:end:skip]

print("\n5.")
s="i am\n good\t boy"# escape sequence=if there is \than it is escape sequence
print(s)