"""Simple Pygame GUI for Connect Four using the AI in connect4_ai.py.
If pygame is not installed, this script will print instructions.
"""
try:
    import pygame
except Exception:
    print("Pygame is required for the GUI. Install with: pip install pygame")
    raise

from games import ConnectFour
from connect4_ai import make_alpha_beta_player


def draw_board(screen, game, state, cell_size=80, margin=10):
    h = game.h
    v = game.v
    width = v * cell_size + 2 * margin
    height = h * cell_size + 2 * margin
    # background
    screen.fill((30, 30, 60))
    # draw slots
    for r in range(1, h + 1):
        for c in range(1, v + 1):
            x = margin + (c - 1) * cell_size + cell_size // 2
            y = margin + (r - 1) * cell_size + cell_size // 2
            pygame.draw.circle(screen, (200, 200, 255), (x, y), cell_size // 2 - 6)
    # draw pieces
    for (xpos, ypos), val in state.board.items():
        cx = margin + (ypos - 1) * cell_size + cell_size // 2
        cy = margin + (xpos - 1) * cell_size + cell_size // 2
        if val == 'X':
            color = (220, 50, 50)
        else:
            color = (240, 200, 0)
        pygame.draw.circle(screen, color, (cx, cy), cell_size // 2 - 12)


def run_gui(depth=4, ai_first=False):
    pygame.init()
    game = ConnectFour()
    h = game.h
    v = game.v
    cell_size = 80
    margin = 10
    width = v * cell_size + 2 * margin
    height = h * cell_size + 2 * margin + 40
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Connect Four - GUI')
    font = pygame.font.SysFont(None, 24)

    ai_player = make_alpha_beta_player(depth=depth)
    human_is_X = not ai_first

    def new_game(ai_first_local=ai_first):
        state = game.initial
        return state

    state = game.initial
    running = True
    clock = pygame.time.Clock()
    my_ai = ai_player

    # If AI goes first
    if ai_first:
        move = my_ai(game, state)
        state = game.result(state, move)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    state = game.initial
                elif event.key == pygame.K_UP:
                    depth += 1
                    my_ai = make_alpha_beta_player(depth=depth)
                elif event.key == pygame.K_DOWN and depth > 1:
                    depth -= 1
                    my_ai = make_alpha_beta_player(depth=depth)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                # compute column clicked
                col = (mx - margin) // cell_size + 1
                if 1 <= col <= v:
                    # find legal moves in this column
                    actions = game.actions(state)
                    col_moves = [m for m in actions if m[1] == col]
                    if col_moves:
                        move = max(col_moves, key=lambda t: t[0])
                        state = game.result(state, move)
                        # after human move, check terminal
                        if game.terminal_test(state):
                            pass
                        else:
                            # AI move
                            move = my_ai(game, state)
                            state = game.result(state, move)

        # draw
        draw_board(screen, game, state, cell_size=cell_size, margin=margin)
        info_surf = font.render(f'Depth: {depth}  (UP/DOWN to change)    Press R to restart', True, (240, 240, 240))
        screen.blit(info_surf, (10, height - 36))

        if game.terminal_test(state):
            util = game.utility(state, game.to_move(game.initial))
            if util > 0:
                msg = 'X wins'
            elif util < 0:
                msg = 'O wins'
            else:
                msg = 'Draw'
            t_surf = font.render('Game over: ' + msg + '  Press R to restart', True, (255, 220, 220))
            screen.blit(t_surf, (10, height - 20))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == '__main__':
    run_gui()
