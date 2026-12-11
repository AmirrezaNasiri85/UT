# Defining the each object in the map.
class Space():
    def __init__(self, shape: str) -> None:
        self.shape = shape
        self.visited: bool = False
    
# Getting inputs.
def get_input():
    rows, columns = map(int, input().split(" "))
    field: list = []
    for _ in range(rows):
        field_row: list[Space] = []
        for __ in range(columns):
            shape: str = input()
            field_row.append(Space(shape))
        field.append(field_row)
    return rows, columns, field


movements:dict = {
    "up" : -1,
    "down" : 1,
    "right" : 1,
    "left" : -1
}
def inspect_area(field: list[list[Space]], row: int, column: int):
    field[row][column].visited = True
    if row + movements["up"] >= 0 and field[row + movements["up"]][column].shape == ".":
        inspect_area(field, row + movements["up"], column)
    elif row + movements["down"] <= (len(field) - 1) and field[row + movements["down"]][column].shape == ".":
        inspect_area(field, row + movements["down"], column)
    elif column + movements["right"] < len(field[0]) and field[row][column + movements["left"]].shape == ".":
        inspect_area(field, row, column + movements["right"])
    elif column + movements["left"] >= 0 and  field[row][column + movements["left"]].shape == ".":
        inspect_area(field, row, column + movements["left"])
    return True
    
# Main proccess.
def sea_counting(field: list[list[Space]], rows_count: int, columns_count: int):
    sea_counts: int = 0
    for row in range(rows_count):
        for column in range(columns_count):
            if field[rows][columns].shape == "." and field[rows][columns].visited == False:
                inspect_area(field, row, columns)
                sea_counts += 1 
    return sea_counts


def main(field: list[list[Space]], rows_count: int, columns_count: int):
    seas = sea_counting(field, rows_count, columns_count)
    print(seas)


if __name__ == "__main__" :
    rows, columns, field = get_input()
    main(field, rows, columns)