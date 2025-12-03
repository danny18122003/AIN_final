"""Connect Four AI: heuristic evaluation and alpha-beta cutoff player.
"""
from games import ConnectFour, alpha_beta_cutoff_search


def board_to_matrix(state, game):
    """Convert state.board (dict with 1-based (x,y)) to 0-based matrix rows x cols.
    Returns list of lists with '.' for empty, 'X' or 'O' for pieces.
    """
    h = game.h
    v = game.v
    mat = [['.' for _ in range(v)] for _ in range(h)]
    for (x, y), val in state.board.items():
        # x,y are 1-based in games.py
        mat[x - 1][y - 1] = val
    return mat


def score_window(window, player):
    """Score a window (list of 4 cells) for player symbol.
    window contains '.', 'X', or 'O'.
    """
    opponent = 'O' if player == 'X' else 'X'
    p_count = window.count(player)
    o_count = window.count(opponent)
    empty = window.count('.')
    if p_count == 4:
        return 100000
    if p_count == 3 and empty == 1:
        return 100
    if p_count == 2 and empty == 2:
        return 10
    if o_count == 3 and empty == 1:
        # opponent threat, large negative
        return -120
    return 0


def connect4_eval(state, player):
    """Heuristic evaluation for Connect Four relative to `player`.
    Higher is better for `player`.
    """
    game = ConnectFour()
    mat = board_to_matrix(state, game)
    h = game.h
    v = game.v
    score = 0

    # Score center column control
    center_col = v // 2
    center_count = 0
    for r in range(h):
        if mat[r][center_col] == player:
            center_count += 1
    score += center_count * 3

    # Check all windows of length 4
    for r in range(h):
        for c in range(v):
            # horizontal (to the right)
            if c + 3 < v:
                window = [mat[r][c + i] for i in range(4)]
                score += score_window(window, player)
            # vertical (downwards)
            if r + 3 < h:
                window = [mat[r + i][c] for i in range(4)]
                score += score_window(window, player)
            # diagonal down-right
            if r + 3 < h and c + 3 < v:
                window = [mat[r + i][c + i] for i in range(4)]
                score += score_window(window, player)
            # diagonal down-left
            if r + 3 < h and c - 3 >= 0:
                window = [mat[r + i][c - i] for i in range(4)]
                score += score_window(window, player)

    return score


def make_alpha_beta_player(depth=4):
    """Return a player function that uses alpha_beta_cutoff_search with the
    connect4_eval heuristic and the given search depth.
    """
    def player(game, state):
        root_player = game.to_move(state)

        def eval_fn(s, rp=root_player):
            return connect4_eval(s, rp)

        # Use our local alpha-beta with simple move ordering and stats
        action, stats = alpha_beta_cutoff_search_with_stats(state, game, d=depth, eval_fn=eval_fn)
        return action

    return player


def order_moves(game, state, actions, player):
    """Order moves by proximity to center column and shallow heuristic to improve pruning."""
    # center column preference
    center = game.v // 2 + 1

    def move_key(m):
        # prefer moves in center columns (smaller distance)
        col = m[1]
        dist = abs(col - center)
        return dist

    return sorted(actions, key=move_key)


def alpha_beta_cutoff_search_with_stats(state, game, d=4, cutoff_test=None, eval_fn=None):
    """Alpha-beta cutoff search that returns (best_action, stats).
    stats contains node_count and time_spent (seconds).
    This duplicates logic from games.alpha_beta_cutoff_search but adds move ordering and node counting.
    """
    import time

    player = game.to_move(state)
    node_count = 0

    def default_cutoff(state, depth):
        return depth > d or game.terminal_test(state)

    cutoff_test = cutoff_test or default_cutoff
    eval_fn = eval_fn or (lambda s: game.utility(s, player))

    start_time = time.time()

    def max_value(state, alpha, beta, depth):
        nonlocal node_count
        node_count += 1
        if cutoff_test(state, depth):
            return eval_fn(state)
        v = -float('inf')
        actions = game.actions(state)
        actions = order_moves(game, state, actions, player)
        for a in actions:
            v = max(v, min_value(game.result(state, a), alpha, beta, depth + 1))
            if v >= beta:
                return v
            alpha = max(alpha, v)
        return v

    def min_value(state, alpha, beta, depth):
        nonlocal node_count
        node_count += 1
        if cutoff_test(state, depth):
            return eval_fn(state)
        v = float('inf')
        actions = game.actions(state)
        actions = order_moves(game, state, actions, player)
        for a in actions:
            v = min(v, max_value(game.result(state, a), alpha, beta, depth + 1))
            if v <= alpha:
                return v
            beta = min(beta, v)
        return v

    best_score = -float('inf')
    beta = float('inf')
    best_action = None
    actions = game.actions(state)
    actions = order_moves(game, state, actions, player)
    for a in actions:
        v = min_value(game.result(state, a), best_score, beta, 1)
        if v > best_score:
            best_score = v
            best_action = a

    time_spent = time.time() - start_time
    stats = {'node_count': node_count, 'time': time_spent, 'best_score': best_score}
    return best_action, stats


def human_player_by_column(game, state):
    """Ask human for a column (1..v) and convert to a legal move from game.actions(state).
    """
    actions = game.actions(state)
    if not actions:
        return None
    v = game.v
    print('\nCurrent board:')
    game.display(state)
    print('\nEnter a column number (1-{}). Available moves:'.format(v))
    # Show available columns
    cols = sorted({y for (x, y) in actions})
    print('Columns with space:', cols)
    while True:
        try:
            s = input('Choose column: ')
            col = int(s)
            if col not in cols:
                print('Column not available, choose from', cols)
                continue
            # pick the move in this column with largest x (bottom-most)
            col_moves = [m for m in actions if m[1] == col]
            move = max(col_moves, key=lambda t: t[0])
            return move
        except Exception as e:
            print('Invalid input:', e)
