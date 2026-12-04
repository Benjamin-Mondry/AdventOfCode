def file_reader(input_file):
    res = ""
    with open(input_file) as file:
        for line in file:
            res += line
    return res.strip()


# waypoint_finder("input.txt")
def distance(colour, pattern, total, start_waypoint):
    # stores our positions {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    # used instead of tryna do back tracking when pattern repeats
    pre_process_positions = {}

    for i in range(len(pattern)):
        pre_process_positions[pattern[i]] = i

    start_position = pre_process_positions[start_waypoint]

    end_position = pre_process_positions[colour]

    if start_position >= end_position:
        total += len(pattern) - (start_position - end_position)

    else:
        total += end_position - start_position

    start_waypoint = colour

    return total, start_waypoint


def waypoint_finder(input_txt):
    input = file_reader(input_txt)
    pattern = "roygbv"
    total = 0
    start_waypoint = "r"

    for colour in input:
        total, start_waypoint = distance(colour, pattern, total, start_waypoint)

    return total


print(waypoint_finder("input.txt"))
