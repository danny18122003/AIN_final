"""Simple benchmark runner: AI vs Random at different depths."""
from games import ConnectFour, random_player
from connect4_ai import make_alpha_beta_player, alpha_beta_cutoff_search_with_stats
import time


def play_game_with_players(game, players):
    state = game.initial
    while True:
        for player in players:
            move = player(game, state)
            state = game.result(state, move)
            if game.terminal_test(state):
                return game.utility(state, game.to_move(game.initial))


def benchmark(n_games=10, depths=(4, 6)):
    results = {}
    for depth in depths:
        print(f'Running depth={depth} for {n_games} games (AI vs Random)')
        wins = 0
        total_time = 0.0
        total_nodes = 0
        for i in range(n_games):
            game = ConnectFour()
            ai = make_alpha_beta_player(depth=depth)
            # AI plays first
            players = [ai, random_player]
            # play but measure only AI think time via stats calls inside our search when invoked
            # We will run a simplified loop where we ask AI for moves and random for others
            state = game.initial
            while True:
                # AI move
                start = time.time()
                # call search with stats on root state
                def eval_fn(s, rp=game.to_move(state)):
                    from connect4_ai import connect4_eval
                    return connect4_eval(s, rp)
                action, stats = alpha_beta_cutoff_search_with_stats(state, game, d=depth, eval_fn=eval_fn)
                total_time += stats['time']
                total_nodes += stats['node_count']
                state = game.result(state, action)
                if game.terminal_test(state):
                    util = game.utility(state, game.to_move(game.initial))
                    if util > 0:
                        wins += 1
                    break
                # random move
                rmove = random_player(game, state)
                state = game.result(state, rmove)
                if game.terminal_test(state):
                    util = game.utility(state, game.to_move(game.initial))
                    if util > 0:
                        wins += 1
                    break
        avg_winrate = wins / n_games
        avg_time = total_time / n_games
        avg_nodes = total_nodes / n_games
        results[depth] = {'wins': wins, 'winrate': avg_winrate, 'avg_time': avg_time, 'avg_nodes': avg_nodes}
        print(f'Depth {depth}: wins {wins}/{n_games}, avg_time {avg_time:.3f}s, avg_nodes {avg_nodes:.1f}')
    return results


if __name__ == '__main__':
    res = benchmark(n_games=6, depths=(4, 6))
    print('Done', res)
