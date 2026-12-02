
__author__ = "Maximilian Geitner"
__date__ = "02.12.2026"

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
# assign each color one position index starting with zero
OFFSET_RED = 0
OFFSET_ORANGE = 1
OFFSET_YELLOW = 2
OFFSET_GREEN = 3
OFFSET_BLUE = 4
OFFSET_VIOLET = 5

# helper function calculating distance between two colors
# Note: only move forward
def calculate_distance(cur_offset: int, dest_color: str):
    dest_offset = 0
    if dest_color == "r":
        dest_offset = OFFSET_RED
    elif dest_color == "o":
        dest_offset = OFFSET_ORANGE
    elif dest_color == "y":
        dest_offset = OFFSET_YELLOW
    elif dest_color == "g":
        dest_offset = OFFSET_GREEN
    elif dest_color == "b":
        dest_offset = OFFSET_BLUE
    elif dest_color == "v":
        dest_offset = OFFSET_VIOLET
    difference = abs(cur_offset - dest_offset)
    if cur_offset > dest_offset:
        return 6 - difference, dest_offset
    if difference == 0:
        return 6, dest_offset
    return difference, dest_offset

if __name__ == '__main__':

    use_example = False
    filename = "input.txt"
    if use_example:
        filename = "example.txt"

    # 1.) Read Input
    instructions = []

    with open(filename) as file:
        for line in file:
            line = line.replace("\n", "")
            instructions = line
    current_offset = 0
    dist_traveled = 0
    # 2.) Take given input and compute required distance between the given waypoints
    for instruction in instructions:
        diff_dist, next_offset = calculate_distance(current_offset, instruction)
        current_offset = next_offset
        dist_traveled += diff_dist

    print("Solution Day 2 Part 1: ", dist_traveled)
