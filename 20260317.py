#print(value1,value2,sep='',end='\n')
#eval是去掉外层引号

#字符串型的操作与格式化

print(ord("1")) #获取unicode码
print(chr(49)) #由unicode码获取字符
#unicode码大小：1 - A - a 

#字符序号
'''
字符:0 1 2 3 ... len-1
    -(len) ... -1
'''

#切片 <string>[<start>:<end>:step] step为步长，默认初值为0,负号表示倒序
vstr="中国共产党"
vstr[2:5] #注意：不包括终值

greet="hello-john"
#反序要求左边对应的位置在右边对应的位置右,否则必为空
print(greet[:5:-1])
print(greet[-1:5:-1])
print(greet[0:5:-1])

#format方法
x="习近平新时代中国特色主义思想"
print("{0:*^30.8}".format(x))
print("{0:h^20.3f}".format(12345.67890))

#一个转义字符长度为1

'''
字符串操作方法
x="hi"
x.lower()
x.upper()
x.capitalize()
x.title()
x.swapcase()

x.find("i“) 若找到第一个,返回它对应的索引
x.rfind("h") 从右边开始找
x.replace()

x.strip(str t) 只删除头尾的...
x.lstrip(str t) x.rstrip(str t) 左边，右边  

isalnum()数字或字母 isalpha() isdigit() isspace() isupper() islower()

x.split(str s) 由s作为分隔符
x.count(str s) 统计有多少个s
x.center(int len)
x.startwith(str s, int start, int len) ? -> bool
x.endwith() 同理
'''