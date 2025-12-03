
# Connect Four AI (student project)

This project extends the AIMA starter code (`games.py`) with a working Connect Four AI that meets the assignment requirements: Minimax with alpha-beta pruning, a custom heuristic, a playable interface (console + GUI), and benchmark/tests to evaluate performance at different search depths.

Summary of what was added (over the original starter code):

- `connect4_ai.py`
	- A custom heuristic evaluator `connect4_eval(state, player)` that scores every 4-cell "window" on the board (counts of 2-in-row, 3-in-row, blocking opponent threats), plus a center-column control bonus.
	- `alpha_beta_cutoff_search_with_stats(...)`: an alpha-beta cutoff implementation extended with simple move ordering (center-first), node counting and time measurement for benchmarking.
	- `make_alpha_beta_player(depth)`: factory that returns a player function using the cutoff search and the heuristic.
	- `human_player_by_column`: a small helper to let a human play via console by entering a column number.

- `play_connect4.py`
	- Console runner to play Human vs AI (choose `--depth` and `--ai-first`). It uses the `ConnectFour` rules from `games.py` and the AI in `connect4_ai.py`.

- `connect4_gui.py` (optional GUI)
	- A minimal Pygame-based GUI for interactive play (click a column, AI replies). Use `pip install pygame` to enable it.

- `run_benchmarks.py`
	- Simple benchmark harness to play AI (depth 4, 6, etc.) vs a `random_player` and report wins, average thinking time and nodes visited.

- `tests/test_connect4.py`
	- Basic unit tests (heuristic preference for center, AI returns legal moves). These tests pass in this workspace.

Why these changes were necessary
- The original `games.py` provides the Connect Four rules and generic minimax / alpha-beta functions, but it does not include a domain-specific heuristic or an AI player wrapper that uses a cutoff search with an evaluation function. The assignment requires an AI that can look ahead a fixed number of plies and evaluate non-terminal states, so the `connect4_ai.py` implements that.

Requirements & Installation

You need Python 3.7+ (this repository targets 3.7+). Optional packages:

- `pygame` (only if you want the GUI):

```powershell
pip install pygame
```

No other packages are required beyond the repository baseline.

Full step-by-step setup (fresh clone)

1. Clone the repository:

```powershell
git clone https://github.com/aimacode/aima-python.git
cd aima-python
```

2. Install Python dependencies used by the main project (if you haven't already):

```powershell
pip install -r requirements.txt
```

3. Initialize & update submodules (data files used across AIMA projects):

```powershell
git submodule init
git submodule update
```

4. (Optional, GUI) Install pygame if you plan to use the GUI:

```powershell
pip install pygame
```

5. Install pytest (if you want to run tests):

```powershell
pip install pytest
```

6. Run the provided unit tests for the Connect Four additions:

```powershell
pytest -q tests/test_connect4.py
```

If all tests pass, you should be ready to run the console runner or GUI.

How to run (console)

- Play Human vs AI (default human goes first) at depth 4:

```powershell
python play_connect4.py --depth 4
```

- Let AI go first:

```powershell
python play_connect4.py --depth 4 --ai-first
```

Notes:
- `--depth` is the search depth in plies (half-moves). For example `--depth 4` means the AI looks 4 plies ahead.
- Use depth 4 for responsive play and depth 6 for stronger play (but slower). See the "Benchmarks" section below for example timings.

How to run (GUI)

If you installed `pygame` you can run the GUI:

```powershell
python connect4_gui.py
```

GUI controls:
- Click a column to place your piece.
- UP/DOWN keys increase/decrease AI depth.
- `R` restarts the game.

Running tests

Run the included tests with pytest:

```powershell
pytest -q tests/test_connect4.py
```

Benchmarks (example)

The provided `run_benchmarks.py` runs a small set of AI vs random games and reports wins, average AI thinking time and average number of nodes visited. Example results from a short sample run on this machine:

- Depth 4: avg_time ≈ 0.84s, avg_nodes ≈ 8.7k (AI won 6/6 in the sample)
- Depth 6: avg_time ≈ 4.23s, avg_nodes ≈ 42.9k (AI won 6/6 in the sample)

These numbers are only illustrative: the exact node counts and timings depend strongly on the board positions and the machine. Alpha-beta pruning + move ordering causes actual nodes visited to be much smaller than the worst-case branching b^d.

Design notes (heuristic and search)

- Heuristic: `connect4_eval` scans all 4-cell windows (horizontal, vertical, and two diagonals). For each window it assigns scores such as:
	- 4-in-row (win): very large positive
	- 3-in-row + 1 empty: large positive
	- 2-in-row + 2 empty: moderate positive
	- opponent 3-in-row + 1 empty: large negative (threat to block)
	- center column pieces get a small positive bonus (center control is important in Connect Four)

- Search: we use an alpha-beta cutoff search that stops at `depth` plies and evaluates the leaf with the heuristic. To improve pruning and speed we apply a simple move ordering that prefers columns closer to the center.

Possible improvements (optional)

- Iterative deepening with a time limit per move (allows variable depth depending on time budget).
- Transposition table (hash table) to avoid re-evaluating identical positions.
- Bitboard representation (faster board operations) and better move ordering heuristics.
- A nicer GUI (animations, undo, menu) or a logging system for automated experiments.

If you want, I can implement any of the improvements above (for example: time‑limited iterative deepening or a small pygame UI enhancement).

Contact / Notes for submission

If you prepare this for submission, include a short writeup describing the heuristic and experiments (win rates at depths 4 and 6, timings). The code added lives in the following files:

`connect4_ai.py`, `play_connect4.py`, `connect4_gui.py`, `run_benchmarks.py`, `tests/test_connect4.py`.

