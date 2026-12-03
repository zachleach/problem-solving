#!/bin/python3

# 2026.12.03, by @zachleach


program = ""
with open("2.input") as f:
    program = f.read().strip()

hypothetical_waypoints = "roygbv" * (len(program) + 1000)

robot_position_ptr = 0
for next_waypoint_color in program:
    # if already at current color, go to the next waypoint of that color
    if hypothetical_waypoints[robot_position_ptr] == next_waypoint_color:
        robot_position_ptr += 1

    # walk to the next waypoint
    while hypothetical_waypoints[robot_position_ptr] != next_waypoint_color:
        robot_position_ptr += 1

print(robot_position_ptr)

from collections import Counter
counter = Counter(program)

# V R O Y G B V
# Counter({'r': 298, 'g': 187, 'y': 171, 'o': 133, 'v': 131})

rearranged_program = ""
rearranged_program += 'r' * counter['r'] 
rearranged_program += 'v' * counter['v'] 
rearranged_program += 'b' * counter['b'] 
rearranged_program += 'g' * counter['g'] 
rearranged_program += 'y' * counter['y'] 
rearranged_program += 'o' * counter['o'] 

robot_position_ptr = 0
for next_waypoint_color in rearranged_program:
    # if already at current color, go to the next waypoint of that color
    if hypothetical_waypoints[robot_position_ptr] == next_waypoint_color:
        robot_position_ptr += 1

    # walk to the next waypoint
    while hypothetical_waypoints[robot_position_ptr] != next_waypoint_color:
        robot_position_ptr += 1

print(robot_position_ptr)

