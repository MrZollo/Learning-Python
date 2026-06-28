"""""num1=7
num2=4

#math
print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)
print(num1*num2)
print(num1**num2)
print(num1%num2)
print(num1//num2)

#boolean
print(num1!=num2)
print(num1==num2)

#membership
print(2 in [1,2,3])
print(2 not in [1,2,3])

#identity
print(0 is not False)
print(2 is 2.0)

#exercise1
a=20
b=10
c=15
d=5
e=0

e=(a+b)*c/d
print(e)

e=((a+b)*c)/d
print(e)

e=(a+b)*(c/d)
print(e)
13
e=a+(b*c)/d
print(e)

#exercise2
q=int(input("1 Num: "))
w=int(input("2 Num: "))

q=q%w
w=w%q

print(q, w)

#exercise3
x=0
y=1
a=x^y
b=x|y
c=x&y
print(a, b, c)
print(a + b + c)

txt="The best things in life are free!"
print("expensive" not in txt)


print(7*1432)
print(7+10017)
print(7-(-10031))


#1/2 * w * t

a=int(input("Enter Base: "))
b=int(input("Enter Height: "))

print("Area :", int((1/2)*a*b))


x=int(input("Enter Num 1: "))
y=int(input("Enter Num 2: "))
# print("Answer: ", (x+y)*(x+y))
print(f"( {x} + {y} ) ^ 2 =", int(x+y)*(x+y))

x=int(input("Enter Your Birth Year: "))
print(f"Your Age is: {2025-x} years old")

"""

print("apple", "banana", "cherry", sep=", ")

print("\nhello", end=" ") 
print("world!")

print("\nPython", "is", "fun", sep="-", end="!\n")
