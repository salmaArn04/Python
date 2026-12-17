#!/usr/bin/env python3

import sys
import re

if len(sys.argv) == 3:
    matches = len(re.findall(sys.argv[1],sys.argv[2]))
    if matches >= 1:
        print(matches)
    else:
        print("none")
    
else:
    print("none")