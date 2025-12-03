"""Console runner for Connect Four using the AI from connect4_ai.py."""
from games import ConnectFour, random_player
from connect4_ai import make_alpha_beta_player, human_player_by_column
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--depth', type=int, default=4, help='search depth for AI')
    parser.add_argument('--ai-first', action='store_true', help='AI plays first')
    args = parser.parse_args()

    game = ConnectFour()
    ai_player = make_alpha_beta_player(depth=args.depth)
    human = human_player_by_column

    if args.ai_first:
        players = [ai_player, human]
    else:
        players = [human, ai_player]

    print('Starting Connect Four. Depth =', args.depth)
    print('To move, enter a column number (1-{}).'.format(game.v))
    result = game.play_game(*players)
    print('Game ended. Utility:', result)


if __name__ == '__main__':
    main()
