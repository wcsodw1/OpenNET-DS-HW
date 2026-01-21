# board is a 3x3 matrix of symbols after one spin
# board[row][col]

WINNING_PATTERNS = [
    # 4.1 top-left 2x2
    [(0,0), (0,1), (1,0), (1,1)],
    # 4.2 top-right 2x2
    [(0,1), (0,2), (1,1), (1,2)],
    # 4.3 bottom-left 2x2
    [(1,0), (1,1), (2,0), (2,1)],
    # 4.4 bottom-right 2x2
    [(1,1), (1,2), (2,1), (2,2)],
    # 4.5 full 3x3
    [(r, c) for r in range(3) for c in range(3)]
]

def evaluate_spin(board, bet, symbol_multiplier):
    total_payout = 0

    for pattern in WINNING_PATTERNS:
        symbols = [board[r][c] for (r, c) in pattern]

        # check if all symbols in the pattern are the same
        if len(set(symbols)) == 1:
            symbol = symbols[0]
            multiplier = symbol_multiplier[symbol]

            if len(pattern) == 9:
                payout = bet * multiplier * 5
            else:
                payout = bet * multiplier

            total_payout += payout

    return total_payout
