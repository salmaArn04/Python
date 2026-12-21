#!/usr/bin/env python3

def array_of_names(names):
    full_name = []
    for first_name,last_name in names.items():
        full_name.append(first_name.capitalize() + " " + last_name.capitalize())
    return full_name


persons = {
                "jean": "valjean",
                "grace": "hopper",
                "xavier": "niel",
                "fifi": "brindacier"
                }
print(array_of_names(persons))