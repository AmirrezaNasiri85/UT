def merge_lists(numbers, temp, left, mid, right):
    i = left
    j = mid
    k = left

    while i < mid and j < right:
        if numbers[i] <= numbers[j]:
            temp[k] = numbers[i]
            i += 1
        else:
            temp[k] = numbers[j]
            j += 1

        k += 1

    while i < mid:
        temp[k] = numbers[i]
        i += 1
        k += 1

    while j < right:
        temp[k] = numbers[j]
        j += 1
        k += 1

    for ـ in range(left, right):
        numbers[ـ] = temp[ـ]


def merge_sort(numbers, temp, left, right):
    if right - left <= 1:
        return

    mid = (left + right) // 2

    merge_sort(numbers, temp, left, mid)
    merge_sort(numbers, temp, mid, right)

    merge_lists(numbers, temp, left, mid, right)


def main_process(numbers_count: int) -> None:
    input_numbers = list(map(int, input().split()))

    given_numbers = []
    medians = []

    for num in input_numbers[:numbers_count]:
        given_numbers.append(num)

        temp = [0] * len(given_numbers)

        merge_sort(
            given_numbers,
            temp,
            0,
            len(given_numbers)
        )

        middle = len(given_numbers) // 2

        if len(given_numbers) % 2:
            median = given_numbers[middle]
        else:
            median = given_numbers[middle - 1]

        medians.append(median)

    print(*medians)


if __name__ == "__main__":
    numbers_count = int(input())
    main_process(numbers_count)