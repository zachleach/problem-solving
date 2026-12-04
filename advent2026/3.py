#!/bin/python3

# 2026.12.03, by @zachleach

matrix = []
with open("3.input") as f:
    file_content = f.read()
    matrix = [line for line in file_content.splitlines()]

# 141 => 140 * 141 * 281 / 6 => 924,490
# doable brute force just check the corners of every possible square

for square_size in range(0, 141):
    square_count = (141 - square_size + 1) ** 2
    for i in range(0, 1


'''
for square_size in range(0, 141):
	square_count = (141 - square_size + 1) ** 2		# e.g., 5 maximum with square size 3 means 3 checks per line horizontal and 3 checks d
	for i in range(0, 141 - square_size)



e.g., 
get_corners(2, 0, 3) -> [(0, 0), (0, 1), (1, 0), (1, 1)]
get_corners(2, 1, 3) -> [(0, 1), (0, 2), (1, 1), (1, 2)]
get_corners(2, 0, 3) -> [(1, 0), (1, 1), (2, 0), (2, 1)]
get_corners(2, 3, 3) -> [(1, 1), (1, 2), (2, 1), (2, 2)]

you're just getting a square but like shift the origin


for (dy, dx) in [(0, 0), (0, n), (n, 0), (n, n)]:
	y, x = yy + dy, xx + dx


def get_corners(square_size, square_num, max_size)
	
'''

