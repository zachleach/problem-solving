#!/bin/python3

# 2026.12.03, by @zachleach

matrix = []
with open("3.input") as f:
    file_content = f.read()
    matrix = [line for line in file_content.splitlines()]

# 141 => 140 * 141 * 281 / 6 => 924,490
# doable brute force: just check the corners of every possible square

count = 0
for square_size in range(2, 141):
    squares_per_row = 141 - square_size + 1
    total_squares_this_size_in_matrix = squares_per_row ** 2

    for square_id in range(0, total_squares_this_size_in_matrix):
        row = square_id // squares_per_row
        col = square_id % squares_per_row
        offset = square_size - 1
        # top left, top right, bot left, bot right
        coords = [(row, col), (row, col + offset), (row + offset, col), (row + offset, col + offset)] 
        flag = True
        for (y, x) in coords:
            if matrix[y][x] != '#':
                flag = False
                break
        count += flag
    
print(count)

count = 0
for square_size in range(2, 141):
    squares_per_row = 141 - square_size + 1
    total_squares_this_size_in_matrix = squares_per_row ** 2

    for square_id in range(0, total_squares_this_size_in_matrix):
        row = square_id // squares_per_row
        col = square_id % squares_per_row
        offset = square_size - 1

        for i in range(0, square_size - 1):
            coords = [(row + i, col), (row, col + offset - i), (row + offset, col + i), (row + offset - i, col + offset)] 
            flag = True
            for (y, x) in coords:
                if matrix[y][x] != '#':
                    flag = False
                    break
            count += flag

print(count)



