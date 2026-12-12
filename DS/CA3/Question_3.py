import heapq


directions = [
    (-1, -1),
    (-1, 1),
    (1, -1),
    (1, 1)
]
# Dijkstra algorithm to find the min distance.
def dijkstra(grid: list, start: tuple, destination: tuple,
            row_count: int, column_count: int):
    INF = float("inf")

    dist = [
        [INF] * (column_count + 1)
        for _ in range(row_count + 1)
    ]

    dist[start[0]][start[1]] = 0

    # using min heap to find the min distance in the neigbors. 
    heap = [(0, start[0], start[1])]
    while heap:
        current_dist, x, y = heapq.heappop(heap)

        if current_dist > dist[x][y]:
            continue

        if (x, y) == destination:
            return current_dist

        for dx, dy in directions:

            new_x = x + dx
            new_y = y + dy

            if not (0 <= new_x <= row_count and 0 <= new_y <= column_count):
                continue

            cell_x = min(x, new_x)
            cell_y = min(y, new_y)

            if dx == dy:
                required_diagonal = "\\"
            else:
                required_diagonal = "/"

            if grid[cell_x][cell_y] == required_diagonal:
                weight = 0
            else:
                weight = 1

            new_dist = current_dist + weight

            if new_dist < dist[new_x][new_y]:

                dist[new_x][new_y] = new_dist

                heapq.heappush(
                    heap,
                    (new_dist, new_x, new_y)
                )

    return -1


def main():
    row_count, column_count = map(int, input().split())

    start = tuple(map(int, input().split()))
    destination = tuple(map(int, input().split()))

    grid = [
        input().strip()
        for _ in range(row_count)
    ]

    print(dijkstra(grid, start, destination, row_count, column_count))


if __name__ == "__main__":
    main()