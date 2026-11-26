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
            [ 1, 0, 0,  -1, 0, 0, 0 ],
            [ -1, -1, 0, 0, 0, -1, -1 ],
            [ -1, 0, -1, 0, -1, 0, -1 ],
            [ 0, -1, -1, 0, -1, -1, 0 ]
        ]
    
    def get(self, row: int, col: int):
        return self.grid[row][col]

    def __str__(self) -> str:
        return "\n".join(" ".join(str(cell) for cell in row) for row in self.grid)

    """Game phase"""
    def runGame(self):
        piecesJ1 = 9
        piecesJ2 = 9
        playerPlaying = 1
        # Phase 1 (normal part)
        while piecesJ1 > 3 and piecesJ2 > 3:

            # move piece si possible
            pieceSelected = self.selectPieceForPlayer(playerPlaying)
            emptyCell = self.selectEmptyPlace(playerPlaying)
            while not self.isMovablePiece(pieceSelected, emptyCell):
                print("Enter possible values !!! ")
                pieceSelected = self.selectPieceForPlayer(playerPlaying)
                emptyCell = self.selectEmptyPlace(playerPlaying)

            self.grid[pieceSelected[0]][pieceSelected[1]] = 0
            self.grid[emptyCell[0]][emptyCell[1]] = playerPlaying

            print(self.__str__())
            playerPlaying = 2 if playerPlaying == 1 else 1
            

            # Si trois en ligne ou colonne, suppression de la pièce qu'on veut
            # passage à l'autre joueur

        
        # Phase 2 (big jumps part)
        # while piecesJ1 > 2 and piecesJ2 > 2:

    def isMovablePiece(self, placeFrom, placeTo):
        # at this moment we know placeFrom is a piece and placeTo is an empty cell

        # vertical move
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
        # horizontal move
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
                if ((placeFrom[0]+1 == placeTo[0]) and placeFrom[0] != 2) or ((placeFrom[0]-1 == placeTo[1]) and placeFrom[0] != 4):
                    return True
                else:
                    return False
        else:
            return False


    """ Init Board from player (putting piece phase)"""
    def initBoardByPlayers(self):

        for i in range(9):

            # Part for J1 to set its piece
            answerJ1 = self.selectEmptyPlace(1)

            self.grid[answerJ1[0]][answerJ1[1]] = 1
            print(self)

            # Part for J2 to set its piece
            answerJ2 = self.selectEmptyPlace(2)
            
            self.grid[answerJ2[0]][answerJ2[1]] = 2
            print(self)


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
        print(cell)
        if cell == playerPlaying:
            return True
        else:
            return False
