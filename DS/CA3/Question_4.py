class Space:
    def __init__(self, shape: str) -> None:
        self.shape = shape
        self.visited = False


def get_input():
    rows, columns = map(int, input().split())

    field = []

    for _ in range(rows):
        shapes = input().strip()
        field_row = [Space(obj) for obj in shapes]
        field.append(field_row)

    return rows, columns, field


movements = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, 1),   # Right
    (0, -1)   # Left
]

def inspect_area(field, row, column, rows_count, columns_count):
    tree_stack = [(row, column)]
    field[row][column].visited = True

    while tree_stack:
        current_row, current_column = tree_stack.pop()

        for row_direction, column_direction in movements:
            new_row = current_row + row_direction
            new_column = current_column + column_direction

            if (0 <= new_row < rows_count and
                0 <= new_column < columns_count):

                neighbor = field[new_row][new_column]

                if neighbor.shape == "." and not neighbor.visited:
                    neighbor.visited = True
                    tree_stack.append((new_row, new_column))
                    
def sea_counting(field, rows_count, columns_count):
    sea_counts = 0

    for row in range(rows_count):
        for column in range(columns_count):

            if (field[row][column].shape == "." and
                not field[row][column].visited):

                inspect_area(field, row, column, rows_count, columns_count)
                sea_counts += 1

    return sea_counts


def main(field, rows_count, columns_count):
    print(sea_counting(field, rows_count, columns_count))


if __name__ == "__main__":
    rows, columns, field = get_input()
    main(field, rows, columns)