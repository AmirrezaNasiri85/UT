import heapq


# Get inputs.
def get_input():
    row_count, column_count = map(int, input().split(" "))
    source_x, source_y = map(int, input().split(" "))
    destination_x, destination_y = map(int, input().split(" "))
    
    field: list[list[str]] = []
    for row in range(row_count):
        shapes = input().strip()
        row_filed = [obj for obj in shapes]
        field.append(row_filed)
        
    return (source_x, source_y), (destination_x, destination_y), (field)

# Main procces.
def find_best_path(source: tuple, destination: tuple, field: list[list[str]]):
    pass


if __name__ == "__main__":
    pass