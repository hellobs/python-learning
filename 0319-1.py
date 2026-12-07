'''str1 = input()
index = eval(input())
str2=input()
targets=str1[index-1]
str1=str1.replace(targets,str2,1)
print(str1)'''


def gcd(a,b):
    while (b!=0):
        temp=a%b
        a=b
        b=temp
    return a

def lcm(a,b):
    return int(abs(a*b)/gcd(a,b))

a=eval(input("请输入第一个整数:"))
b=eval(input("请输入第二个整数:"))
print("{}、{}的最小公倍数是{}".format(a,b,lcm(a,b)))
