def get_input():
    row, column = map(int, input().split(" "))
    source_x, source_y = map(int, input().split(" "))
    destination_x, destination_y = map(int, input().split(" "))

    cabels: list = []

    for _ in range(row):
        input_cabels: list = list(input().split(" "))
        cabels.append(input_cabels)

    return row, column, source_x, source_y, destination_x, destination_y, cabels

def main(row: int, column: int, source_x: int, source_y: int
        , destination_x: int, destination_y: int, cabels: list):
    pass

if __name__ == '__main__':
    row, column, source_x, source_y, destination_x, destination_y, cabels = get_input()
    main(row, column, source_x, source_y, destination_x, destination_y, cabels)