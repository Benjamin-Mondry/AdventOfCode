def file_reader(input_file):
    with open(input_file) as file:
        input_array = [int(line) for line in file]
    return input_array


def three_most_common_id(input_txt):
    # O(n(logn) + m) solution, definitely over complicated it )
    input = file_reader(input_txt)

    if len(input) <= 1:
        print("invalid input")

    max_num = max(input)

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

    # need to pop all the damn indexes with value of 0 occurences, cuz we did pythonic way of populating array.
    # after this we just grab first 3 cuz its sorted, but would be easier if i just avid sort and grap occurences directly, will be linear instead of nlogn + k
    while res[0][1] == 0:
        res.pop(0)

    three_smallest = 1
    for smallest in range(0, 3, 1):
        three_smallest *= res[smallest][0]

    return three_smallest


print(three_most_common_id("input.txt"))
