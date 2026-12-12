import heapq


directions: list[tuple] = [
    (1, 1),
    (1, -1),
    (-1, 1),
    (-1, -1)
]
def dijkstra(field: list, destination: tuple, source: tuple, rows_count: int, colums_count: int):
    INF = float("inf")

    dist = [
        [INF] * (colums_count + 1)
        for _ in range(rows_count + 1)
    ]

    dist[source[0]][source[1]] = 0
    heap = [
        (0, source[0], source[1])
    ]
    while heap:
        current_disatnce, x, y, =  heapq.heappop(heap)
        
        if current_disatnce > dist[x][y]:
            continue
        if (x, y) == destination:
            return current_disatnce

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if not (0 <= nx <= rows_count and 0 <= ny <= colums_count):
                continue

            cell_x = min(x, nx)
            cell_y = min(y, ny)

            if dx == dy:
                required_diagonal = "\\"
            else:
                required_diagonal = "/"

            if field[cell_x][cell_y] == required_diagonal:
                weight = 0
            else:
                weight = 1

            new_distance = current_disatnce + weight
            if new_distance < dist[nx][ny]:
                dist[nx][ny] = new_distance
                heapq.heappush(
                    heap,
                    (new_distance, nx, ny)
                )
    return -1 
                
                