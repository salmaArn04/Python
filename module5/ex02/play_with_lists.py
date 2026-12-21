#!/usr/bin/env python3

numbers = [2, 8, 9, 48, 8, 22, -12, 2]

new_list = []
for num in numbers:
    if num > 5:
       new_list.append(num + 2)

print(f"Original list: {numbers}")
print(f"New list: {new_list}")