def merge_lists(left_list: list, right_list: list) -> list:
    final_list = []
    index_left = 0
    index_right = 0

    len_left: int = len(left_list)
    len_right: int = len(right_list)

    while index_left < len_left and index_right < len_right:
        if left_list[index_left] <= right_list[index_right]:
            final_list.append(left_list[index_left])
            index_left += 1
        else:
            final_list.append(right_list[index_right])
            index_right += 1

    final_list.extend(left_list[index_left:])
    final_list.extend(right_list[index_right:])

    return final_list


def merge_sort(numbers_list: list) -> list:
    if len(numbers_list) <= 1:
        return numbers_list

    mid_index = len(numbers_list) // 2
    left_list = numbers_list[:mid_index]
    right_list = numbers_list[mid_index:]

    sorted_left = merge_sort(left_list)
    sorted_right = merge_sort(right_list)

    return merge_lists(sorted_left, sorted_right)


def main_process(numbers_count: int) -> None:
    input_numbers = list(map(int, input().split()))

    given_numbers = []
    medians = []

    for num in input_numbers[:numbers_count]:
        given_numbers.append(num)

        sorted_numbers = merge_sort(given_numbers)
        length_sorted_numbers: int = len(sorted_numbers)
        middle = length_sorted_numbers // 2

        if length_sorted_numbers % 2 == 1:
            median = sorted_numbers[middle]
        else:
            median = sorted_numbers[middle - 1]

        medians.append(median)

    print(*(medians))


if __name__ == "__main__":
    numbers_count = int(input())
    main_process(numbers_count)
