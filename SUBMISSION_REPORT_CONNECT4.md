# Connect Four AI — Submission Report

This short report summarizes the Connect Four AI student project (what was added, how it works, how to run the code and reproduce the experiments). Include this report when submitting the project for grading.

Overview
- Project implements a Connect Four agent on top of the AIMA starter code (`games.py`).
- Core features implemented:
  - Minimax with alpha-beta pruning and cutoff search
  - Custom heuristic evaluation for non-terminal states
  - Console runner and a Pygame GUI for interactive play
  - Benchmark harness and unit tests

Files added
- `connect4_ai.py`: evaluator, player factory, alpha-beta-with-stats, move ordering
- `play_connect4.py`: console runner (human vs AI)
- `connect4_gui.py`: simple Pygame GUI (click to play)
- `run_benchmarks.py`: AI vs random benchmark harness
- `tests/test_connect4.py`: unit tests
- `README_CONNECT4.md`: user guide and setup steps
- `SUBMISSION_REPORT_CONNECT4.md`: this report

Heuristic design
- Representation: `games.ConnectFour` represents the board as a dict of (x,y) → 'X'/'O'. The evaluator converts this into a 2D matrix for scanning.
- The evaluator scans all 4-cell windows (horizontal, vertical, diagonal) and scores each window relative to the player:
  - 4-in-a-row for player: +100000 (winning)
  - 3-in-a-row + 1 empty for player: +100
  - 2-in-a-row + 2 empty for player: +10
  - opponent 3-in-a-row + 1 empty: -120 (threat to block)
  - center column pieces: small bonus (+3 per piece)

Search & optimizations
- `alpha_beta_cutoff_search_with_stats` performs cutoff alpha-beta search to depth `d` (plies), counts nodes and measures time.
- Simple move ordering: prefer moves in columns closer to the center — greatly improves pruning.

How to run (reproducible steps)
1. Clone and setup (see `README_CONNECT4.md` for full commands):

```powershell
git clone https://github.com/aimacode/aima-python.git
cd aima-python
pip install -r requirements.txt
git submodule init
git submodule update
pip install pytest
pip install pygame   # optional, only for GUI
```

2. Run tests:
```powershell
pytest -q tests/test_connect4.py
```

3. Play console game (depth 4):
```powershell
python play_connect4.py --depth 4
```

4. Play GUI (if pygame installed):
```powershell
python connect4_gui.py
```

5. Run benchmark (example):
```powershell
python run_benchmarks.py
```

Example benchmark results (sample run on this machine)
- Depth 4: avg_time ≈ 0.84s, avg_nodes ≈ 8.7k, AI wins 6/6 (sample of 6 games)
- Depth 6: avg_time ≈ 4.23s, avg_nodes ≈ 42.9k, AI wins 6/6 (sample of 6 games)

Notes for graders
- The evaluator and search code live in `connect4_ai.py`. The implementation uses the `ConnectFour` class and `Game` framework already present in `games.py`.
- To replicate experiments, run `run_benchmarks.py` and increase `n_games` if needed (be aware runtime increases with depth).

Suggested submission contents
- `connect4_ai.py` (source)
- `play_connect4.py` and/or `connect4_gui.py` (runners)
- `tests/test_connect4.py` (unit tests)
- `README_CONNECT4.md` and this report `SUBMISSION_REPORT_CONNECT4.md`

Potential future improvements (for extra credit)
- Iterative deepening with a time limit per move so AI can use allotted time efficiently.
- Transposition table (Zobrist hashing) to cache evaluated positions.
- Bitboard representation for faster move generation and evaluation.
- More sophisticated evaluation features (e.g., open-3 vs closed-3 distinction, pattern tables).

Academic honesty
- If part of coursework, include a short note on what parts are original and any external resources consulted (e.g., Keith Galli tutorial was used as background reference only).
