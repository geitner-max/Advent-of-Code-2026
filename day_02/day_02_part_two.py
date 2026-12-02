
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

# helper function mapping color to offset position
def map_offset(dest_color):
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
    return dest_offset

# helper function calculating distance between two colors
# Note: only move forward
def calculate_distance(cur_offset: int, dest_color: str):
    dest_offset = map_offset(dest_color)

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

    solution = 0

    # 1.) Read Input
    instructions = []

    with open(filename) as file:
        for line in file:
            line = line.replace("\n", "")
            instructions = line
    current_offset = 0
    dist_traveled = 0
    # 2.) Rearrange program in such an order that the maximum length occurs
    # a) count color occurrences
    # b) put same color waypoints next to each other (distance is 6)
    # c) two differently colored waypoints should have a distance of 5 (e.g. from red to violet)
    offset_count = [0] * 6
    for instruction in instructions:
        offset = map_offset(instruction)
        offset_count[offset] += 1
    # red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
    rearranged_instructions = "r" * offset_count[OFFSET_RED] + "v" * offset_count[OFFSET_VIOLET] + "b" * offset_count[OFFSET_BLUE]
    rearranged_instructions += "g" * offset_count[OFFSET_GREEN] + "y" * offset_count[OFFSET_YELLOW] + "o" * offset_count[OFFSET_ORANGE]
    # 3.) Execute calculation with the same logic as part one
    for instruction in rearranged_instructions:
        diff_dist, next_offset = calculate_distance(current_offset, instruction)
        current_offset = next_offset
        dist_traveled += diff_dist

    print("Solution Day 2 Part 2: ", dist_traveled)
