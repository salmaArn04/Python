#!/usr/bin/env python3

def famous_births(scientists):
    for name in sorted(scientists, key = lambda name: scientists[name]["date_of_birth"]):
        print(f"{scientists[name]['name']} is a great scientist born in {scientists[name]['date_of_birth']}.")

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)