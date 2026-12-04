import json

class Board:
    """
    7x7 grid for the "Marelle" game

    -1: Inaccessible cell
    0: Empty cell
    1: White Piece
    2: Black Piece
    """
    def __init__(self) -> None:
        self.grid: list[list[int]] = [
            [ 0, -1, -1, 0, -1, -1, 0 ],
            [ -1, 0, -1, 0, -1, 0, -1 ],
            [ -1, -1, 0, 0, 0, -1, -1 ],
            [ 0, 0, 0,  -1, 0, 0, 0 ],
            [ -1, -1, 0, 0, 0, -1, -1 ],
            [ -1, 0, -1, 0, -1, 0, -1 ],
            [ 0, -1, -1, 0, -1, -1, 0 ]
        ]
    
    def get(self, row: int, col: int) -> int:
        return self.grid[row][col]

    def __str__(self) -> str:
        return "\n".join(" ".join(str(cell) for cell in row) for row in self.grid)

    """Game phase"""
    def runGame(self):
        playerPlaying = 1
        # Phase 2 (normal moves) and Phase 3 (jumps for a player with 3 pieces)
        while True:
            # End of game : a player has less than 3 pieces
            if self.countPieces(1) < 3:
                self.announceWinner(2)
                return
            if self.countPieces(2) < 3:
                self.announceWinner(1)
                return

            # Player with exactly 3 pieces can jump anywhere (no more barrier)
            flying = self.countPieces(playerPlaying) == 3
            if flying:
                print(f"P{playerPlaying} has only 3 pieces : he can jump on any empty cell !")

            # End of game : player cannot move at all
            if not self.hasMovablePiece(playerPlaying, flying):
                print(f"P{playerPlaying} is blocked and cannot move !")
                self.announceWinner(2 if playerPlaying == 1 else 1)
                return

            # move piece (only a piece that can really move can be selected)
            pieceSelected = self.selectMovablePiece(playerPlaying, flying)
            emptyCell = self.selectEmptyPlace(playerPlaying)
            while not self.isMovablePiece(pieceSelected, emptyCell, flying):
                print("Enter possible values !!! ")
                emptyCell = self.selectEmptyPlace(playerPlaying)

            self.grid[pieceSelected[0]][pieceSelected[1]] = 0
            self.grid[emptyCell[0]][emptyCell[1]] = playerPlaying

            print(self)

            # If three in a row or column, remove the chosen enemy piece
            self.verifyMoulinAndRemovePiece(playerPlaying, emptyCell)

            # switch to the other player
            playerPlaying = 2 if playerPlaying == 1 else 1

    def announceWinner(self, winner):
        print(f"Game over ! P{winner} wins the game !!!")

    def getMills(self):
        # All the 16 mills (lines of 3 points) of the board
        mills = []
        for i in range(7):
            if i in [0, 6]:
                mills.append([(i, 0), (i, 3), (i, 6)])
                mills.append([(0, i), (3, i), (6, i)])
            if i in [1, 5]:
                mills.append([(i, 1), (i, 3), (i, 5)])
                mills.append([(1, i), (3, i), (5, i)])
            if i in [2, 4]:
                mills.append([(i, 2), (i, 3), (i, 4)])
                mills.append([(2, i), (3, i), (4, i)])
            if i == 3:
                mills.append([(i, 0), (i, 1), (i, 2)])
                mills.append([(i, 4), (i, 5), (i, 6)])
                mills.append([(0, i), (1, i), (2, i)])
                mills.append([(4, i), (5, i), (6, i)])
        return mills

    def isInMill(self, row, col):
        # True if the piece on (row, col) is part of a closed mill
        player = self.grid[row][col]
        if player <= 0:
            return False
        for mill in self.getMills():
            if (row, col) in mill and all(self.grid[r][c] == player for r, c in mill):
                return True
        return False

    def countPieces(self, player):
        return sum(row.count(player) for row in self.grid)

    def verifyMoulinAndRemovePiece(self, playerPlaying, cell):
        # Only the mills containing the cell just played are checked (new mill only)
        enemy = 2 if playerPlaying == 1 else 1
        if self.isInMill(cell[0], cell[1]):
            print(f"P{playerPlaying} closed a mill !")
            self.removePiece(enemy, playerPlaying)

    def getRemovablePieces(self, enemyId):
        # Pieces in a closed mill are protected, unless all enemy pieces are in a mill
        enemyPieces = [[r, c] for r in range(7) for c in range(7) if self.grid[r][c] == enemyId]
        removable = [p for p in enemyPieces if not self.isInMill(p[0], p[1])]
        if len(removable) == 0:
            removable = enemyPieces
        return removable

    def removePiece(self, enemyId, playerPlaying):
        removable = self.getRemovablePieces(enemyId)
        piece = self.parse_cell(input(f"P{playerPlaying} : Pick the enemy piece you want to remove (A-G/1-7) : "))
        while piece == None or piece not in removable:
            piece = self.parse_cell(input(f"P{playerPlaying} : Could you enter a removable enemy piece (A-G/1-7) "))
        self.grid[piece[0]][piece[1]] = 0
        print(self)

    def isMovablePiece(self, placeFrom, placeTo, flying=False):
        # at this moment we know placeFrom is a piece and placeTo is an empty cell

        # jump (player with 3 pieces) : no barrier
        if flying:
            return True

        # horizontal move (same row)
        if placeFrom[0] == placeTo[0]:
            if placeFrom[0] in [0,6]:
                if placeFrom[1]+3 == placeTo[1] or placeFrom[1]-3 == placeTo[1]:
                    return True
                else:
                    return False
            if placeFrom[0] in [1,5]:
                if placeFrom[1]+2 == placeTo[1] or placeFrom[1]-2 == placeTo[1]:
                    return True
                else:
                    return False
            if placeFrom[0] in [2,4]:
                if placeFrom[1]+1 == placeTo[1] or placeFrom[1]-1 == placeTo[1]:
                    return True
                else:
                    return False
            if placeFrom[0] == 3:
                if ((placeFrom[1]+1 == placeTo[1]) and placeFrom[1] != 2) or ((placeFrom[1]-1 == placeTo[1]) and placeFrom[1] != 4):
                    return True
                else:
                    return False
        # vertical move (same column)
        elif placeFrom[1] == placeTo[1]:
            if placeFrom[1] in [0,6]:
                if placeFrom[0]+3 == placeTo[0] or placeFrom[0]-3 == placeTo[0]:
                    return True
                else:
                    return False
            if placeFrom[1] in [1,5]:
                if placeFrom[0]+2 == placeTo[0] or placeFrom[0]-2 == placeTo[0]:
                    return True
                else:
                    return False
            if placeFrom[1] in [2,4]:
                if placeFrom[0]+1 == placeTo[0] or placeFrom[0]-1 == placeTo[0]:
                    return True
                else:
                    return False
            if placeFrom[1] == 3:
                if ((placeFrom[0]+1 == placeTo[0]) and placeFrom[0] != 2) or ((placeFrom[0]-1 == placeTo[0]) and placeFrom[0] != 4):
                    return True
                else:
                    return False
        return False

    def canPieceMove(self, piece, flying=False):
        # True if the piece has at least one possible destination
        for r in range(7):
            for c in range(7):
                if self.isValidEmptyCell(r, c) and self.isMovablePiece(piece, [r, c], flying):
                    return True
        return False

    def hasMovablePiece(self, playerPlaying, flying=False):
        for r in range(7):
            for c in range(7):
                if self.grid[r][c] == playerPlaying and self.canPieceMove([r, c], flying):
                    return True
        return False


    """ Init Board from player (putting piece phase)"""
    def initBoardByPlayers(self):
        for i in range(9):

            # Part for J1 to set its piece
            answerJ1 = self.selectEmptyPlace(1)

            self.grid[answerJ1[0]][answerJ1[1]] = 1
            print(self)
            self.verifyMoulinAndRemovePiece(1, answerJ1)

            # Part for J2 to set its piece
            answerJ2 = self.selectEmptyPlace(2)

            self.grid[answerJ2[0]][answerJ2[1]] = 2
            print(self)
            self.verifyMoulinAndRemovePiece(2, answerJ2)


    """Helpers"""
    def selectEmptyPlace(self, playerPlaying):
        piecePlace = self.parse_cell(input(f"P{playerPlaying} : Give an empty cell to put your piece on (A-G/1-7) : "))
        while piecePlace == None or not self.isValidEmptyCell(piecePlace[0], piecePlace[1]):
            piecePlace = self.parse_cell(input(f"P{playerPlaying} : Could you enter a valid value (A-G/1-7) "))
        return piecePlace

    def selectPieceForPlayer(self, playerPlaying):
        piecePlace = self.parse_cell(input(f"P{playerPlaying} : Pick the piece you want to move (A-G/1-7) : "))
        while piecePlace == None or not self.isValidPieceSelected(piecePlace[0], piecePlace[1], playerPlaying):
            piecePlace = self.parse_cell(input(f"P{playerPlaying} : Could you enter a valid value (A-G/1-7) "))
        return piecePlace

    def selectMovablePiece(self, playerPlaying, flying=False):
        # Same as selectPieceForPlayer but refuses a piece that cannot move
        piece = self.selectPieceForPlayer(playerPlaying)
        while not self.canPieceMove(piece, flying):
            print("This piece cannot move, choose another one !")
            piece = self.selectPieceForPlayer(playerPlaying)
        return piece

    def parse_cell(self, answer):
        #Convert 'A2' -> [0, 1]. Returns None if the input is invalid.
        answer = answer.strip().upper()

        if len(answer) != 2:
            return None

        letter, number = answer[0], answer[1]

        if letter not in "ABCDEFG" or number not in "1234567":
            return None

        return [int(number) - 1, ord(letter) - ord("A")]


    """Validation Part"""
    def isValidEmptyCell(self, x, y):
        cell = self.grid[x][y]
        if cell == -1 or cell > 0 :
            return False
        else:
            return True

    def isValidPieceSelected(self, x, y, playerPlaying):
        cell = self.grid[x][y]
        if cell == playerPlaying:
            return True
        else:
            return False

    """Persistence (JSON)"""
    def save_to_json(self, filepath: str = "board_state.json", state: dict | None = None) -> None:
        data = {
            "grid": self.grid,
            **(state or {})
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_from_json(self, filepath: str = "board_state.json") -> dict:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        grid = data.get("grid")
        if (
            not isinstance(grid, list)
            or len(grid) != 7
            or any(not isinstance(row, list) or len(row) != 7 for row in grid)
            or any(cell not in (-1, 0, 1, 2) for row in grid for cell in row)
        ):
            raise ValueError("Invalid board format in JSON file.")

        self.grid = grid
        return data
