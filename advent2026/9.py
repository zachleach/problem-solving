#!/bin/python3

# 2026.12.12, by @zachleach


'''
what is the logic for repairing traces
how to repair traces

for one you can start with corners

my mind goes to a repeated sweep approach where you step through each 3x3 sub-matrix and try to fill in what you can
stop when no further changes can be made

3x3 because why


...
F..
L..

only fill in what you know must go there
i'm not sure about the first dot, but i know that for the F it's either 7 or -
i guess you make the determination on what's adjacent

you need two adjacent dots to make a determination



...#..
......
F...F.
L..7..
......
...#..




F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ


-   you know at the corners 
-   you know around obstructions on the outer edges of the grid
-   how do you know stuff off in the middle


...
..F
.7.

look at the . in the middle of this submatrix 
you know that it's not coming from below and it's not coming from the right
it can't be | because | is above AND below
it can't be - because - is left AND right

could it be F, 7, L, or J ?
it can't come from the right; therefore F and L are disqualified
what about 7 or J ?
it can't come from the below; therefore 7 is disqualified 

there's only one option left: J (left and above)

i mean, makes sense
walk through each cell in the grid
check the adjacent cells
see if you can determine something based on what can't be possible

so lets retry in the top left corner

..
..

it's not coming from above or to the left
which eliminates the following
left: 7, J, -
above: L, J

all that's left is F

for simplicity iterating without index out of bounds, we can pad the grid with # so we can iterate starting at 1, 1

or i guess we only care about above and beside so not even a 3x3



there are more cases to consider
ig it's a matter of trying to figure out all the cases

if condition then blank




'''

# 140x140 grid
with open("9.input") as f:
    lines = f.read().splitlines()

for i in range(len(lines)):
    lines[i] = "#" + lines[i] + "#"
lines.insert(0, "#" * 142)
lines.append("#" * 142)

dirty_bit = 1
while dirty_bit:
    dirty_bit = 0
    for i in range(1, 142 - 1):
        for j in range (1, 142 - 1):
            above = lines[i-1][j] in ['|', '7', 'F']
            below = lines[i+1][j] in ['|', 'L', 'J']
            left = lines[i][j-1] in ['-', 'F', 'L']
            right = lines[i][j+1] in ['-', '7', 'J']

            tile = '.'
            if (left and right):
                tile = '-'
            if (left and above):
                tile = 'J'
            if (left and below):
                tile = '7'
            if (right and above):
                tile = 'L'
            if (right and below):
                tile = 'F'
            if (above and below) or not (left and right):
                tile = '|'

            lines[i][j] = tile

            if tile != '.':
                dirty_bit = 1



            



