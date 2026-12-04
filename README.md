# Super duper Marelle project

## Prerequisites

- Python >= 3.12 (pygame 2.6.1 has no wheel for Python 3.14: keep the `.python-version` at 3.12)
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
uv sync
```

## Run project

```bash
uv run src/main.py
```

`uv run src/displayBoard.py` launches exactly the same window.

## How it works

1. `uv run src/main.py` opens the main menu.
2. **Jouer J vs J** starts a game: J1 (yellow) begins.
3. **Placement phase**: each player clicks an empty cell (outlined in green) to
   place one of their 9 pieces. The "Jetons" counter goes down.
4. **Mill**: when 3 pieces of the same player are aligned, the line turns orange
   and the opponent's removable pieces are outlined in red. Click one to take it.
5. **Movement phase** (no piece left in hand): click one of your pieces (blue
   outline), then a green cell to move it to a neighbouring point. With only 3
   pieces left, a player can jump to any empty cell.
6. **End of game**: a player with less than 3 pieces, or with no possible move,
   loses. The end screen shows the winner; **Rejouer** keeps the scores.
7. **Sauvegarder** writes the game to `board_state.json` (in the folder where
   the command was run); **Charger partie** in the main menu restores it.

The display reads and writes the grid of a single `Board` object
(`App.board`): the rules (valid cells, moves, mills, removable pieces, end of
game) all come from `board.py`, the display only handles clicks and drawing.
