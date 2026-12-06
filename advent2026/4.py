#!/bin/python3

# 2026.12.04, by @zachleach

lines = []
with open("4.input") as f:
    lines = f.read().splitlines()

# max length 8 
max_len = -1
for line in lines:
    max_len = max(len(line), max_len)
print(max_len)

# ~4000 lines
print(len(lines))

import itertools

ans = 0
chars = "roygbv"
optimal_solution = []
for line in lines:
    optimal_length = 8
    optimal_len_found = False
    for length in range(1, 9):
        if optimal_len_found == True:
            break
        for cartesian_product in itertools.product(chars, repeat=length):
            brute_force_str = "".join(cartesian_product)
            brute_force_str_repeated = brute_force_str * 8

            flag = True
            for i in range(len(line)):
                if line[i] == '?':
                    continue
                if line[i] != brute_force_str_repeated[i]:
                    flag = False
                    break

            if flag == True:
                optimal_length = length
                optimal_len_found = True
                optimal_solution += [brute_force_str]
                print(optimal_length, line, brute_force_str)
                break
    
    ans += optimal_length

print(ans)


