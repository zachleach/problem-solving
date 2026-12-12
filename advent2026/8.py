#!/bin/python3

# 2026.12.12, by @zachleach

seed = "grbnkwpq"
pass_start = 1349 + 100000000000000
pass_len = 16

algo_stop_len = pass_start + pass_len
password = seed

N = 1
while len(password) < algo_stop_len:
    substr = password[N-1:N-1+N]
    password += substr[::-1]
    N += 1

print(password[pass_start-1:pass_start-1+16])
