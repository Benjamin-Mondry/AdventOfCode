def file_reader(input_file):
    input_array = []
    with open(input_file) as file:
        for line in file:
            input_array.append(int(line))

    return input_array


def three_most_common_id():
    # O(n(logn) + m) solution, definitely over complicated it )
    input = file_reader("input.txt")

    if len(input) <= 1:
        print("invalid input")

    max_num = max(input)

    input.sort()

    size = max_num + 1
    count_array = [0] * size

    # count array for relevant positions in input array
    for num in range(len(input)):
        count_array[input[num]] += 1

    array_to_sort = [None] * len(count_array)

    for i in range(len(array_to_sort)):
        array_to_sort[i] = (i, count_array[i])

    # sort by tuple occurence value, so then we can just grab the top 3 indexes (id's) later
    res = sorted(array_to_sort, key=lambda x: x[1])

    # multiply the 3 most reoccuring id's, and ignore the rest of the list
    total = 1
    for i in range(-1, -4, -1):
        total *= res[i][0]

    return total


print(three_most_common_id())
