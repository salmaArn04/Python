#!/usr/bin/env python3

def find_the_redheads(family):
    result = filter(lambda name : family[name] == "red",family.keys())
    new_list= list(result)
    return new_list

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(dupont_family))