from board import Board

def main():
    game_board = Board()

    print("Initial board :")
    print(game_board)

    game_board.initBoardByPlayers()

    print("Let the show begin !!! ")
    print(game_board)

    game_board.runGame()

if __name__ == "__main__":
    main()