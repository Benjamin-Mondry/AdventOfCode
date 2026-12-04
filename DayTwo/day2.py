def file_reader(input_file):
    res = ""
    with open(input_file) as file:
        for line in file:
            res += line
    return res


# def waypoint_finder(file_txt):
#     input = file_reader(file_txt)
#     print(input)

#     total_distance = None

#     pointer = 0

#     start = input[pointer]
#     print(start)


# waypoint_finder("input.txt")
def distance(string_start, string_end, pattern, total):
    distance_between_strings = 0

    start = pattern[string_start]

    total += distance_between_strings


def waypoint_finder(input):
    pattern = "roygbv"
    total = 0
    position = "r"

    for i in range(len(input)):
        if i == 0 and input[i] == "r":
            total += len(pattern)

        distance(position, i)


print(waypoint_finder("roygbv"))
