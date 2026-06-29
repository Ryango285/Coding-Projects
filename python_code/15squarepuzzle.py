import heapq

end = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,0]]
end_board = tuple(tuple(row) for row in end)
end_dict = {end[i][j]: (i, j) for i in range(4) for j in range(4)}

def manhattan_distance(board):
    distance = 0
    br, bc = 0, 0
    for x in range(4):
        for y in range(4):
            tile = board[x][y]
            if tile != 0:
                end_x, end_y = end_dict[tile]
                distance += abs(x-end_x) + abs(y-end_y)
            else:
                br, bc = x,y
    return distance, br, bc

def reconstruct(prev, m, c):
    moves = []
    current = c
    while current:
        moves.append(m[current])
        current = prev[c]
    moves.pop(0)
    return moves

def solve(board):
    start_board = tuple(tuple(row) for row in board)
    sh, br, bc = manhattan_distance(board)
    pq = [(sh, 0, sh, start_board, None, None, br, bc)]
    visited = {}
    previous = {}
    moves = {}

    while pq:
        f, g, h, board, p, m, br, bc = heapq.heappop(pq)

        if board == end_board:
            return reconstruct(previous, moves)
        
        if board in visited and visited[board] <= g:
            continue
        visited[board] = g
        previous[board] = p
        moves[p] = m

        options = [(-1, 0, "Up"), (1, 0, 'Down'), (0, -1, 'Left'), (0, 1,'Right')]
        for dr, dc, move in options:
            nr, nc = br + dr, bc + dc
            if 0 <= nr < 4 and 0 <= nc < 4:
                new_board_list = [list(row) for row in board]
                new_board_list[br][bc], new_board_list[nr][nc] = new_board_list[nr][nc], new_board_list[br][bc]
                new_board = tuple(tuple(row) for row in new_board_list)

                if new_board not in visited:
                    ng = g + 1
                    tile = board[nr][nc]
                    old_dist = abs(nr - end_dict[tile][0]) + abs(nc - end_dict[tile][1])
                    new_dist = abs(br - end_dict[tile][0]) + abs(bc - end_dict[tile][1])
                    nh = h + (new_dist-old_dist)
                    heapq.heappush(pq, (ng+nh, ng, nh, new_board, board, move, nr, nc))

BOARD = [
    [9, 13, 11, 1],
    [6, 14, 8, 12],
    [0, 7, 3, 2],
    [15, 5, 10, 4]
]
print(solve(BOARD))