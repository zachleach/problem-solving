#!/bin/python3

# 2026.12.08, by @zachleach

functions = {
    "[*6]": lambda n: n * 6,
    "[4]": lambda n: int(str(n) + '4'),
    "[oct]": lambda n: int(oct(n)[2:]),
    "[7]": lambda n: int(str(n) + '7'),
    "[bksp]": lambda n: int(str(n)[:-1]) if len(str(n)) > 1 else 0,
    "[*9]": lambda n: n * 9,
    "[1->9]": lambda n: int(str(n).replace('1', '9')),
    "[/2]": lambda n: n // 2, 
    "[0->9]": lambda n: int(str(n).replace('0', '9'))
}

from itertools import product
cartesian_product = list(product(functions.keys(), repeat=3))

ans = []
for combination in cartesian_product:
    n = 0
    for microwave_input_str in combination:
        func = functions[microwave_input_str]
        n = func(n)
    ans += [n]
    
print(sum(set(ans)))
