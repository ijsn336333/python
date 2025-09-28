a = int(input("第一个输入的数"))
b = int(input("第二个输入的数"))
o = input("输入你要运算的方式,如*,+,-,/")
if o == "+":
 print(a+b)
elif o == "*":
 print(a*b)
elif o == "/":
 if b == 0:
  print("零不是除数!")
 else:
  print(a/b)
elif o == "-":
 print(a-b) #我的第一个程序!
