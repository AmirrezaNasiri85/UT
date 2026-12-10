class Node:
    def __int__(self, index: int, value: int):
        self.aray_index: int = index
        self.value: int = value



# Getting inputs.
def get_input():
    numbers_count, max_distance = map(int, input().split(" "))
    numbers: list[Node] = []
    for _ in range(numbers_count):
        new_number: int = int(input())
        numbers.append(Node(_, new_number))

    return new_number, max_distance


def find_element(numbers_list: list, max_distance: int,  base_numbers: int,
        start: int, end: int):
    pass


# Main process.
def find_appropirate_setd(numbers_list: list, max_distance: int):
    pass