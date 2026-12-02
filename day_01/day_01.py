
__author__ = "Maximilian Geitner"
__date__ = "01.12.2026"

if __name__ == '__main__':

    use_example = False
    filename = "input.txt"
    if use_example:
        filename = "example.txt"

    crate_ids = {}
    # 1.) Read Input
    with open(filename) as file:
        for line in file:
            line = line.replace("\n", "")
            crate_id = int(line)
            if crate_id in crate_ids:
                crate_ids[crate_id] += 1
            else:
                crate_ids[crate_id] = 1

    entries = []
    # 2.) count create_id occurrences and sort by descending order
    for crate_id in crate_ids.keys():
        entries.append((crate_id, crate_ids[crate_id]))
    entries.sort(key=lambda entry: -entry[1])
    # 3.) Multiply the largest three occurrence values
    solution_part_one = entries[0][0] * entries[1][0] * entries[2][0]
    print("Solution Day 1 Part 1: ", solution_part_one)

    # Part 2: Repeat procedure with reverse sorting to identify the three least occurrences
    entries = []
    for crate_id in crate_ids.keys():
        entries.append((crate_id, crate_ids[crate_id]))
    entries.sort(key=lambda entry: entry[1])
    solution_part_two = entries[0][0] * entries[1][0] * entries[2][0]
    print("Solution Day 1 Part 2: ", solution_part_two)
