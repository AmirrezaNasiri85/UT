def get_input():
    numbers_count = int(input())
    numbers_list: list = list(map(int, input().split()))

    return numbers_list

def main(numbers_list: list):
    pass

def merge_lists(left_list: list, right_list: list):
    final_list: list = []

    pass

def merge_sort(numbers_list: list):
    if len(numbers_list) == 1:
        return numbers_list

    mid_index: int = len(numbers_list) / 2
    left_list = numbers_list[0 : mid_index]
    right_list = numbers_list[mid_index + 1 : len(numbers_list) - 1]

    sorted_left = merge_sort(left_list)
    sorted_right = merge_sort(right_list)

    return merge_lists(sorted_left, sorted_right)


if __name__ == "__main__":
    numbers_list = get_input()

    main(numbers_list)