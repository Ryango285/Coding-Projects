end = (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0)
# end_dict = {end[i*4+j]: (i, j) for i in range(4) for j in range(4)}
end_dict = {}
for r in range(4):
    for c in range(4):
        end_dict[r*4+c] = (r,c)

def heuristic(board):
    distance = 0
    br, bc = 0, 0
    for x in range(4):
        for y in range(4):
            tile = board[x*4+y]
            if tile != 0:
                end_x, end_y = end_dict[tile]
                distance += abs(x-end_x) + abs(y-end_y)
            else:
                br, bc = x, y

    conflict = 0
    for row in range(4):
        in_row = []
        for current_col in range(4):
            tile = board[row*4+current_col]
            goal_row = end_dict[tile][0]
            if tile != 0 and goal_row == row:
                goal_col = end_dict[tile][1]
                in_row.append((goal_col, current_col))
        for i in range(len(in_row)):
            for j in range(i+1, len(in_row)):
                if in_row[i][0] > in_row[j][0]:
                    conflict += 2
    
    for col in range(4):
        in_col = []
        for current_row in range(4):
            tile = board[current_row*4+col]
            goal_col = end_dict[tile][1]
            if tile != 0 and goal_col == col:
                goal_row = end_dict[tile][0]
                in_col.append((goal_row, current_row))
        for i in range(len(in_col)):
            for j in range(i+1, len(in_col)):
                if in_col[i][0] > in_col[j][0]:
                    conflict += 2

    return distance+conflict, br, bc

def ida_star(board):
    start = tuple(x for row in board for x in row)
    h, br, bc = heuristic(start)
    threshold = h
    path = {start}

    def search(board, g, threshold, br, bc):
        h, _, _ = heuristic(board)
        f = g+h
        if f > threshold:
            return f, None
        if board == end:
            return "Yes", []
        
        minimum = float("inf")
        for dr, dc, move in [(-1,0,"Up"),(1,0,"Down"),(0,-1,"Left"),(0,1,"Right")]:
            nr, nc = br + dr, bc + dc
            if 0 <= nr < 4 and 0 <= nc < 4:
                b_index, n_index = br*4+bc, nr*4+nc
                tile = board[n_index]
                new_board = list(board)
                new_board[n_index] = 0
                new_board[b_index] = tile
                new_board = tuple(new_board)

                if new_board not in path:
                    path.add(new_board)
                    result, nested_moves = search(new_board, g+1, threshold, nr, nc)
                    if result == "Yes":
                        return "Yes", [move] + nested_moves
                    minimum = min(result, minimum)
                    path.remove(new_board)
        return minimum, None
    
    while True:
        result, solution = search(start, 0, threshold, br, bc)
        if result == "Yes":
            return solution
        threshold = result

BOARD = [
    [2,5,4,9],
    [10,0,6,11],
    [13,8,7,12],
    [1,15,3,14]
]
print(ida_star(BOARD))