
"""
ok so doesn't seem to bad we can just start on row 1 and then go until we find the first tree
then once we find the first tree we keep going until we find the next tree while keeping track
of the distance in between and then go down that same distance. if we get a hit then we go left
and then if there is a hit there then we got a square, so then we keep going the row with the 
first tree we found until another tree that is not the one we just checked
and then we do that for every single one

but i just feel like there is a better way to think about this...will sleep on it...

so the dots are unecessary, and we only really care about the coordinates of each tree 
so we need to convert the big array into a smaller array of tuples to save each coordinate

hm ok so now we have the coordinates for the trees, so now we have to group by row
so we have all the row 0s and then find the distance between each and once we find the distance
look down and see if the bottom right exist
ex: if we have (0,1) tree then we go to the next one which is (0,4) then we know the distance (4-1 = 3)
so we add 3 to the x coordinate of the (0,4) -> (3,4) and see if that exists 
if it does then we check by adding 3 to the x coordinates of the ANCHOR
(0,1) -> (3,1) if all are good then we got one and we look for the next one and repeat

I feel like a list for each row might be better and we jsut have to save which index there is a triee
example for test input = [ [1, 4], [], [], [1, 4], []]
then we just need to find matching numbers and if there is the 4 then we got a square

ok so we can combine both approaches so there is a set for each row

-- PART TWO -- 

welp, I guess part two is a lot more complicated
so can we use what we have and adapt to work on part two

So for the following example
.#...           {1}
....#           {4}
.....       ->  set()
#....           {0}
...#.           {3}
->


so we get our anchor which is 1 and there is nothing more
so then go to next row and get 4, in order to calculate d 
we need to do dr = (r2 - r1), dc = (c2 - c1)
so for this example dr = (1 - 0) & dc = (4 - 1)
which yields dr = 1  dc = 3

So we have tuple: (1 , 3) (+1 row, +3 columns)

so to check if we have bottom right we do (+3 rows, -1 column)
and from there we can check last spot with the same as initial
moves (1, 3) since the distance from the bottom 2 has to be 
the same as the top 2

so does it hold that we can always flip the rows and columns and 
multiply by negative the new column step

lets try another exmaple

..#....         0 {2}
....#..         1 {4}
.#....#         2 {1, 6}
...#...     ->  3 {3}
#....#.         4 {0, 5}
..#....         5 {2}
....#..         6 {4}

so if we pick anchor as row 0 we have column 2 (0, 2)
then the next one is at row 1 position 4 (1, 4)
so the moves is (1, 2)
then if we do the switching and multiplication
we should have (2, -1) so with (2+ rows, -1 column)
we see there is one tree there (2, 1)
and then from that tree at (2, 1) we do (+1, +2)
and we would get (3, 3)

and we found one square successfuly
so then we check the anchor against each on each row
and do that for each one?

will this math hold for not rotating trees
#.#.#       0 {0, 2, 4}
.....       set()
#.#.#   ->  2 {0, 2, 4}
.....       set()
#.#.#       4 {0, 2, 4}

so start at anchor (0,0) then we find the next one at (0,2)
then to get there we need (+0, +2)
and then to find the bottom right we flip and mulitply
so it is (+2, -0) then that is correct
and then do inital movements and we get there


"""

USE_TEST = False  # Flip to False to use input.txt

test_input = """
#######
#######
#######
#######
#######
#######
#######
""".strip().splitlines()

if USE_TEST:
    lines = test_input
else:
    with open("input.txt") as f:
        lines = f.read().splitlines()

trees = []
for r, row in enumerate(lines):
    trees_set = set()
    for c, ch in enumerate(row.strip()):
        if ch == "#":
            trees_set.add(c)
    trees.append(trees_set)

# Now look up for squares
square_count = 0
for r, row in enumerate(trees):
    for c1 in row:
        for c2 in row:
            # since sets are unordered
            if c2 > c1:
                # now here we get the distance between each 
                d = c2 - c1
                # then we check if the bottom right exists by adding the distance to teh current row index
                if r + d < len(trees) and c2 in trees[r + d] and c1 in trees[r + d]:
                    square_count += 1

    
print("Part one answer", square_count)


# ----- Part two ------

# we already have the tree locations above
# so now we have to look up for all squares

square_count = 0
# so we still need to go through each row
for r1, row1 in enumerate(trees):
    # then we find the first anchor tree 
    for c1 in row1:
        # now we have to adapt it so it looks at other rows too
        for r2 in range(r1, len(trees)):
            for c2 in trees[r2]:
                if c2 > c1:
                    # so we calculate the distance from first tree to second one
                    moves = (r2-r1, c2-c1)
                    rev_moves = (moves[1], moves[0] * -1)

                    # and now we need to check if the bottom left tree exists and bound check
                    r_bottom_left = r1 + rev_moves[0]
                    c_bottom_left = c1 + rev_moves[1]
                    if r_bottom_left < len(trees) and c_bottom_left in trees[r_bottom_left]:
                        # then that means bottom left does exist and we just have to the bottom right
                        r_bottom_right = r_bottom_left + moves[0]
                        c_bottom_right = c_bottom_left + moves[1]
                        if r_bottom_right < len(trees) and c_bottom_right in trees[r_bottom_right]:
                            square_count += 1

print("Part two answer:", square_count)