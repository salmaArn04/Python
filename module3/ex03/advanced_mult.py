#!/usr/bin/env python3

table = 0
while table <=10:
    j=0
    print(f"Table of {table}:",end=" ")
    while j <= 10:
        print(f"{table * j}",end=" ")
        j += 1
    print("")
    table += 1
    