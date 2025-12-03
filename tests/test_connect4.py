import time

from games import ConnectFour, random_player
from connect4_ai import connect4_eval, make_alpha_beta_player


def test_connect4_eval_center_preference():
    game = ConnectFour()
    state = game.initial
    # pick a center column move
    actions = game.actions(state)
    # center column index
    center_col = game.v // 2 + 1
    center_moves = [m for m in actions if m[1] == center_col]
    if not center_moves:
        # fallback to any move
        center_moves = [actions[0]]
    center_move = max(center_moves, key=lambda t: t[0])
    state_center = game.result(state, center_move)

    # pick an edge column move (column 1)
    edge_moves = [m for m in actions if m[1] == 1]
    if not edge_moves:
        edge_moves = [actions[0]]
    edge_move = max(edge_moves, key=lambda t: t[0])
    state_edge = game.result(state, edge_move)

    # Evaluate both for player 'X'
    score_center = connect4_eval(state_center, 'X')
    score_edge = connect4_eval(state_edge, 'X')
    assert score_center >= score_edge


def test_ai_move_is_legal_and_noncrashing():
    game = ConnectFour()
    ai = make_alpha_beta_player(depth=2)
    state = game.initial
    # Ask AI for a move and ensure it is legal
    move = ai(game, state)
    assert move in game.actions(state)
