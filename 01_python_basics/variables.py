#program to input 2 numbers and sum

num1 = float(input("Enter first number: ")) #typecasting
num2 = float(input("Enter second number: "))

print(type(num1)) #type check
print(type(num2))

sum = num1 + num2 
print("sum of your numbers is", sum)


#input side of square and calculate area

side = float(input("Enter measurements of Side: ")) #typecasting
print(type(side)) # typecheck

area = side ** 2  # A = Side x Side or A = Side^2
print("Area of Square: ", area)


#input 2 numbers and take average

value1 = float(input("Enter value:" ))
value2 = float(input("Enter value: " ))

average = (value1 + value2)/2
print("Average of values:", average)

#greater than or not

a = float(input("Enter a : "))
b = float(input("Enter b : "))
print( a >= b )
