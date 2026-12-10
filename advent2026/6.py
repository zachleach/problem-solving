#!/bin/python3

# 2026.12.08, by @zachleach

# construct the undirected graph from the file
with open("6.input") as f:
    lines = f.read().splitlines()

from collections import defaultdict
adj_list = defaultdict(set)

for line in lines:
    node = line.split("-")[0]
    neighbors = line.split("-")[1].split(",")
    for neighbor in neighbors:
        adj_list[neighbor].add(node)
        adj_list[node].add(neighbor)

for key, val in adj_list.items():
    adj_list[key] = sorted(list(val))

matrix = [[0 for i in range(41)] for i in range(41)]
corners = [node for node in adj_list.keys() if len(adj_list[node]) == 2]
placed = set()

def print_matrix():
    for i in range(41):
        print(matrix[i])

def deg(node):
    return len(adj_list[node])

start_node = corners[0] 
matrix[0][0] = start_node; placed.add(matrix[0][0])

# construct the matrix from the undirected graph 
# part 1 of 2: construct first row
for j in range(0, 41 - 1):
    node = matrix[0][j]
    neighbors = adj_list[node]
    next_node = [n for n in neighbors if deg(n) != 4 and n not in placed][0]
    matrix[0][j + 1] = next_node; placed.add(next_node)
    
# part 2 of 2: construct remaining rows
for i in range(1, 41):
    for j in range(41):
        above_node = matrix[i - 1][j]
        above_node_neighbors = adj_list[above_node]
        above_node_unplaced_neighbor = [n for n in above_node_neighbors if n not in placed][0]
        matrix[i][j] = above_node_unplaced_neighbor; placed.add(above_node_unplaced_neighbor)

print(matrix[20][20])
