def evaluate_board(board, player, wildcard_ids=None):
    if wildcard_ids is None:
        wildcard_ids = set()

    result = []

    for row in board:
        row_result = []
        for rule in row:
            if rule.id in wildcard_ids:
                row_result.append(True)
            else:
                row_result.append(rule.evaluate(player))
        result.append(row_result)

    return result


def check_bingo(marked):
    size = len(marked)

    # rows
    for row in marked:
        if all(row):
            return True

    # columns
    for c in range(size):
        if all(marked[r][c] for r in range(size)):
            return True

    # diagonals
    if all(marked[i][i] for i in range(size)):
        return True

    if all(marked[i][size - i - 1] for i in range(size)):
        return True

    return False
