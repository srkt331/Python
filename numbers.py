#types
x = 5
y = 5.7
z = 2+3j

print(type(x))
print(type(y))
print(type(z))

a = "24"
print(type(a))
a = int(a)
print(a)
print(a *3)

x = 3
#print(int(x))
y=4
print(complex(x,y))

#Math operators
print(2 + 3)
print(5 - 3)
print(4 * 2)
print(7 / 2)
print(7 // 2) #gives the quetiont as output
print(7 % 2) #gives the remainder as output
print(2 ** 3) # exponent values

x = 2
#x = x + 3
x += 5
print(x)

x -= 5
print(x)

x *= 5
print(x)

#rounding
import math as m

print(2 - 10)
print(abs(2 - 10))

price = 35.5488544
print(round(price))
print(round(price,2))
print(round(price,1))
print(m.floor(price))
print(m.ceil(price))
print(m.trunc(price))
print(int(price))

#random
import random as r
a = r.random()
print(a)
b= r.randint(1,6)
print(b)

#validation
x = 7.0
print(x.is_integer())

x = 7.89
print(x.is_integer())

x = 70
print(isinstance(x, int))

x = 70.51
print(isinstance(x, int))

x = 70.51
print(isinstance(x, float))