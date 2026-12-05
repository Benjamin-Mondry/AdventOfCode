def file_reader(input_file):
    res = ""
    with open(input_file) as file:
        for line in file:
            res += line
    return res.strip()


def greedily_choose_end_position(
    start_waypoint, pattern, pre_process_positions, count_dict
):

    # this function is essentially picking the furthers distance greedily, and then using that as our next waypoint
    # Needed debugger tool to correctly assign the updated end colour and end position as cycling backwards is tricky

    max_distance = len(pattern)
    cycle = pattern + pattern

    index_of_waypoint = pre_process_positions[start_waypoint]

    # this index represents where we start before backtracking in the cycle string, which is easier then checking index boundaries and resetting index
    index_in_second_half = index_of_waypoint + max_distance
    curr_colour = None
    end_position = None

    stop = max_distance - index_in_second_half

    # O(Pattern)
    for val in range(index_in_second_half, stop, -1):
        if count_dict[cycle[val]] >= 1:
            end_position = pre_process_positions[cycle[val]]

            count_dict[cycle[val]] -= 1
            curr_colour = cycle[val]
            break

    return end_position, curr_colour


# waypoint_finder("input.txt")
def distance(pattern, total, start_waypoint, count_dict, pre_process_positions):

    start_position = pre_process_positions[start_waypoint]

    end_position, curr_colour = greedily_choose_end_position(
        start_waypoint, pattern, pre_process_positions, count_dict
    )

    if start_position >= end_position:
        total += len(pattern) - (start_position - end_position)

    else:
        total += end_position - start_position

    start_waypoint = curr_colour

    return total, start_waypoint


def waypoint_finder(input_txt):
    input = file_reader(input_txt)
    pattern = "roygbv"
    total = 0
    start_waypoint = "r"

    # tells us the occurences or available swaps of each waypoint
    count_dict = {}

    for i in range(len(pattern)):
        count_dict[pattern[i]] = 0

    # pre process count so we know what we got available
    for colour in input:
        count_dict[colour] += 1

    # stores our positions {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    # used instead of tryna do back tracking when pattern repeats
    pre_process_positions = {}

    for i in range(len(pattern)):
        pre_process_positions[pattern[i]] = i

    # O(input)
    for colour in input:
        total, start_waypoint = distance(
            colour, pattern, total, start_waypoint, count_dict, pre_process_positions
        )

    return total


print(waypoint_finder("input.txt"))
