def add(a,b):
    sum=a+b
    return sum
def sub(a,b):
    dif=a-b
    return dif
def mul(a,b):
    pro=a*b
    return pro
def div(a,b):
    quo=a/b
    return quo
def shh(a,b):
    pro=(a+b)*3.14
    return pro

a=int(input("enter a number:"))
b=int(input("enter a number:"))
print("1=add")
print("2=subtract")
print("3=multply")
print("4=divide")
men=int(input("enter your choice:"))
if men==1:
    print(add(a,b))
elif men==2:
    print(sub(a,b))
elif men==3:
    print(mul(a,b))
elif men==4:
    print(div(a,b))
else:
    print(shh(a,b))