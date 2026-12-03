import pandas as pd

# import input.txt as a string
with open("input.txt") as f:
    input_string = f.read().strip()

"""
    Goal: Given the current position and a list of all possible next options
        be able to find the next color in the path as fast as possible

    {
        "r": "0", "o": "1", "y": "2", "g": "3", "b": "4", "v": "5",
    }
    
    Ok, so we can easily know where we are currently standing
    so if we start on Red "R" (Dictionary = 1) then we go Yellow "Y" (first step in the input) 
    then we find where in the path that stands (Dictionary = 3)
    Then we do 3 - 1 = 2 which is the correct number of steps
    but now the tricky part is when we have to wrap around

    so if we have current position of Green "G" (Dictionary = 4) then we go red "R"
    then we find where in the path that stands (Dictionary = 1) and we do arithmetic
    1 - 4 = -3 but if we have values of 0 or lower we can add 6 and get the right answer, i think

    lets try with Y (3) to R (1)
    1 - 3 = -2 
    if we add 6 we get 4 which is the correct number of steps

    What happens if we just always add 6 after subtracting 
    {Next Position index} - {Current Position index}

    lets try it out
    R(1) to Y(3)
    3 - 1 = 2 (correct number of steps)
    2 + 6 = 8  <--  too high
    8 modulo 6 = 2 <-- 2 correct
    but then the modulo would break the negative lol

"""

path = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

distance_traveled = 0
current_position = "r"

for s in input_string:
    # so we need to figure out the curr_position
    distance_traveled += ((path[s] - path[current_position]-1) % 6) + 1
    current_position = s

print("Part 1 answer:", distance_traveled)

# --- Part Two ---
"""
Thought before going to bed, so I think we can just get a 
frequency like day 1 of each leter in the input and then just 
see which is the next farthest step from current position, so if we are at red 
then obviously red (0) then we go to V and after all V are exhausted B is the next farthest
then G so we snake back backwards through the index 
all r's -> all v's -> all b's -> all g's -> all y's -> all o's

"""

# turn input string into pandas dataframe
# Needs to make one character one row
program_df = pd.DataFrame(list(input_string), columns=["color"])
color_frequencies = program_df["color"].value_counts()

distance_traveled = 0
current_position = 0

# So we know how many we have of each, now we just have to loop until we are done
"""
    {   
        "r": "0", "o": "1", "y": "2", "g": "3", "b": "4", "v": "5",
    }
    Assume the following Frequencies
    r: 3
    o: 2
    y: 1
    g: 3
    b: 1
    v: 2
    Program:
    r r r o o y g g g b v v
    x x x       x x x x x x
    So we start at red and we do all reds so we have
    r -> r -> r -> r -> v -> v -> b -> g -> g -> g -> y -> o -> o
    ^    6    6    6    5    6    5    5    6    6    5    5    6

"""


# reconstruct string in order with the frequency of each
# but it has to be in order r -> v -> b -> g -> y -> o (Note one might not exist)

# Test that we know the answer to -> 32
# test_string = "rybryb"
# test_df = pd.DataFrame(list(test_string), columns=["color"])
# test_frequencies = test_df["color"].value_counts()


rearranged = "".join(c * color_frequencies.get(c, 0) for c in "rvbgyo")

distance_traveled = 0
current_position = "r"

for s in rearranged:
    # so we need to figure out the curr_position
    distance_traveled += ((path[s] - path[current_position]-1) % 6) + 1
    current_position = s

print("Part 2 answer:", distance_traveled)