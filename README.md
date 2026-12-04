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

## Changes: linking the game logic to the pygame display

The game used to be played in the terminal (`input()` / `print()`), while the
pygame display (`src/display/`) only showed placeholder values. The two are now
linked: the whole game is played with the mouse in the pygame window.

### `src/main.py`

- Launches the pygame display (`display.app.run()`) instead of the terminal
  game loop (`initBoardByPlayers()` then `runGame()`).

### `src/board.py`

- The initial grid is empty: the 4 test pieces left in `__init__` were removed,
  so a game starts with 9 pieces in hand for each player.
- New `getRemovablePieces(enemyId)`: the list of enemy pieces that can be taken
  (pieces in a mill are protected, unless all of them are). This code was
  extracted as is from `removePiece()`, which now calls it.
- `save_to_json()` takes an optional `state` dict, written next to `grid`
  (current player, pieces in hand, scores).
- `load_from_json()` returns the loaded data so the display can read that state.
- The two French comments were translated to English.
- The terminal functions (`runGame`, `initBoardByPlayers`, `selectEmptyPlace`, ...)
  are kept unchanged, they are just no longer called.

### `src/display/app.py`

Every `TODO back-end` was replaced by calls to the `Board` methods:

- `on_board_click()`: places, selects, moves or takes a piece depending on the
  phase of the game and the clicked cell.
- `play()`: puts the piece on the grid, records the last move, colors the mills
  and, if a new mill is closed (`Board.isInMill`), outlines the removable enemy
  pieces in red (`Board.getRemovablePieces`).
- `take_piece()`: removes the clicked enemy piece and updates the "Pris" counter.
- `update_mills()`: orange lines on every closed mill (`Board.getMills`).
- `next_turn()`: switches player and ends the game when the next player has
  less than 3 pieces or cannot move (`Board.countPieces`, `Board.hasMovablePiece`);
  the winner's score is incremented.
- `get_possible_cells()`: green outlines on the cells where the selected piece
  can go (`Board.isMovablePiece`, with jumps allowed at 3 pieces).
- `on_save()` / `on_load()`: use `Board.save_to_json` / `Board.load_from_json`
  on `board_state.json`. Saving is refused while a piece must be taken.
- "Jouer J vs Bot" shows "Mode bot indisponible": there is no bot yet.
- Small helpers: `piece_of()`, `opponent()`, `is_flying()`.

### Other

- `.gitignore`: ignores the save file `board_state.json`.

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
