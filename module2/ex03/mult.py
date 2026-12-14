#!/usr/bin/env python3

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = num1 * num2

print(f"{num1:g} x {num2:g} = {result:g}")

if result > 0:
 print( "The result is positive")

elif result < 0:
  print( "The result is negative")
else:
  print("The result is positive and negative")

