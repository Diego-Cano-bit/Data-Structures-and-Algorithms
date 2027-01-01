# Commented by Antigravity
#
# Sudoku Solver (Backtracking)
# ----------------------------
# Solves a standard 9x9 Sudoku puzzle in place, where `0` represents an empty
# cell. Uses recursive backtracking:
#   1. Find the next empty cell (`0`). If none exist, the puzzle is solved.
#   2. Try digits 1 through 9 in that cell.
#   3. Check whether placing the digit breaks any Sudoku rule (row, column, 3x3 box).
#   4. If valid, place it and recurse. If a dead end is reached later, reset the
#      cell back to `0` (backtrack) and try the next digit.
#
# Time Complexity:  O(9^k) worst case, where k is the number of empty cells
# Space Complexity: O(k) for the recursion call stack (board is modified in place)

# Sample 9x9 puzzle (`0` = empty cell).
puzzle = [
    [0, 0, 2, 0, 0, 8, 0, 0, 0],
    [0, 0, 0, 0, 0, 3, 7, 6, 2],
    [4, 3, 0, 0, 0, 0, 8, 0, 0],
    [0, 5, 0, 0, 3, 0, 0, 9, 0],
    [0, 4, 0, 0, 0, 0, 0, 2, 6],
    [0, 0, 0, 4, 6, 7, 0, 0, 0],
    [0, 8, 6, 7, 0, 4, 0, 0, 0],
    [0, 0, 0, 5, 1, 9, 0, 0, 8],
    [1, 7, 0, 0, 0, 6, 0, 0, 5]
]


# Prints the board row by row, displaying empty cells (`0`) as `*`.
def print_board(board):
    for row in board:
        print(' '.join(str(num) if num else '*' for num in row))


# Scans top-to-bottom, left-to-right for the first empty cell (`0`).
# Returns `(row, col)` if found, or `None` when the board is completely filled.
def find_empty_cell(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None


# Checks whether placing `num` at `(row, col)` satisfies all three Sudoku rules.
def is_valid(board, row, col, num):
    # Rule 1: `num` must not already appear in the same row.
    if num in board[row]:
        return False

    # Rule 2: `num` must not already appear in the same column.
    for r in range(9):
        if board[r][col] == num:
            return False

    # Rule 3: `num` must not already appear in the same 3x3 subgrid.
    # Integer division by 3 then multiplying by 3 snaps to the box's top-left corner.
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if board[r][c] == num:
                return False

    return True


# Recursively solves the Sudoku board in place using backtracking.
def solve(board):
    empty_cell = find_empty_cell(board)
    # Base case: no empty cells left means the puzzle is solved.
    if empty_cell is None:
        return True

    row, col = empty_cell

    # Try every candidate digit from 1 to 9.
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            # Place the candidate digit tentatively.
            board[row][col] = num
            # Recurse to solve the rest of the board.
            if solve(board):
                return True
            # Dead end reached: undo the placement and try the next digit.
            board[row][col] = 0

    # No digit 1-9 worked here, so signal the caller to backtrack.
    return False


# Display the initial puzzle, solve it, and print the result.
print('Puzzle to solve:')
print_board(puzzle)

if solve(puzzle):
    print('\nSolved puzzle:')
    print_board(puzzle)
else:
    print('\nThe puzzle is unsolvable.')