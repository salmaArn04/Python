#!/usr/bin/env python3

import sys

if len(sys.argv) == 3:
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])
    if num1 < num2:
        print(list(range(num1,num2+1)))
    else:
        print("none")
 
else:
    print("none")