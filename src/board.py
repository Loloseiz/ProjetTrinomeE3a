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
            [ -1, -1, 2, 1, 0, -1, -1 ],
            [ 0, 0, 0,  -1, 0, 0, 0 ],
            [ -1, -1, 0, 0, 0, -1, -1 ],
            [ -1, 2, -1, 0, -1, 0, -1 ],
            [ 1, -1, -1, 0, -1, -1, 0 ]
        ]
    
    def get(self, row: int, col: int) -> int:
        return self.grid[row][col]

    def __str__(self) -> str:
        return "\n".join(" ".join(str(cell) for cell in row) for row in self.grid)
