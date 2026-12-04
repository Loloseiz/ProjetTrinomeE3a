"""Main window and display loop: main menu, help and game screens."""
import pygame

from board import Board

from .board_view import (
    draw_board,
    draw_ghost_piece,
    draw_highlights,
    draw_last_move,
    pixel_to_cell,
)
from .button import Button
from .constants import (
    BACKGROUND_COLOR,
    BLACK_COLOR,
    BLACK_COLOR_NAME,
    BLACK_PIECE,
    BUTTON_HEIGHT,
    BUTTON_SPACING,
    BUTTON_WIDTH,
    CAPTURE_COLOR,
    EMPTY_CELL,
    FONT_SIZE,
    FPS,
    GRID_SIZE,
    MARGIN,
    MENU_FONT_SIZE,
    MODE_PLAYER_VS_BOT,
    MODE_PLAYER_VS_PLAYER,
    POSSIBLE_COLOR,
    SELECTED_COLOR,
    STARTING_PIECES,
    TITLE_FONT_SIZE,
    WHITE_COLOR,
    WHITE_COLOR_NAME,
    WHITE_PIECE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from .end_screen import EndScreen
from .header import draw_header
from .help_screen import HelpScreen
from .instruction import CAPTURE_TEXT, MOVE_TEXT, PLACE_TEXT, draw_instruction
from .main_menu import MainMenu
from .notification import Notification
from .player_panel import LEFT, RIGHT, PlayerInfo, draw_player_panel

# Screens of the application
MENU_SCREEN = "menu"
GAME_SCREEN = "game"
HELP_SCREEN = "help"


class App:
    """Holds everything the display needs and switches between the screens."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Marelle")
        self.clock = pygame.time.Clock()

        # Fonts are created once, before the loop (None = pygame's built-in font)
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.menu_font = pygame.font.Font(None, MENU_FONT_SIZE)
        self.title_font = pygame.font.Font(None, TITLE_FONT_SIZE)

        self.notification = Notification()
        self.current_screen = MENU_SCREEN
        self.game_mode = None          # MODE_PLAYER_VS_PLAYER or MODE_PLAYER_VS_BOT
        self.running = True

        self.main_menu = MainMenu(self.screen, [
            ("Jouer J vs J", self.on_play_vs_player),
            ("Jouer J vs Bot", self.on_play_vs_bot),
            ("Charger partie", self.on_load),
            ("Aide", self.on_help),
            ("Quitter", self.on_quit),
        ])
        self.help_screen = HelpScreen(self.screen, self.on_menu)
        self.end_screen = EndScreen(self.screen, self.on_replay, self.on_menu)

        save_rect = pygame.Rect(MARGIN, WINDOW_HEIGHT - MARGIN - BUTTON_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT)
        backToMenu_rect = save_rect.move(0, -(BUTTON_HEIGHT + BUTTON_SPACING))   # just above "Sauvegarder"
        self.save_button = Button(save_rect, "Sauvegarder", self.on_save)
        self.backToMenu_button = Button(backToMenu_rect, "Retour au menu", self.on_back_to_menu)

        self.board = None
        self.player_1 = None
        self.player_2 = None
        self.current_player = None
        self.selected_cell = None      # (row, col) of the piece picked to be moved
        self.capture_cells = []        # (row, col) of the pieces that can be taken
        self.mills = []                # mills to color, each a list of 3 (row, col)
        self.last_move = None          # (start, end) cells, start is None for a placement
        self.winner = None             # PlayerInfo of the winner once the game is over

    # ---------- Actions of the buttons ----------

    def start_new_game(self, mode):
        """Reset the game state and show the game screen."""
        self.game_mode = mode
        self.board = Board()
        self.player_1 = PlayerInfo("J1", WHITE_COLOR, WHITE_COLOR_NAME, pieces_in_hand=STARTING_PIECES, captured=0)
        self.player_2 = PlayerInfo("J2", BLACK_COLOR, BLACK_COLOR_NAME, pieces_in_hand=STARTING_PIECES, captured=0)
        self.current_player = self.player_1
        self.selected_cell = None
        self.capture_cells = []
        self.mills = []
        self.last_move = None
        self.winner = None
        self.current_screen = GAME_SCREEN

    def on_play_vs_player(self):
        self.start_new_game(MODE_PLAYER_VS_PLAYER)

    def on_play_vs_bot(self):
        self.notification.show("Mode bot indisponible")

    def on_load(self):
        board = Board()
        try:
            data = board.load_from_json()
        except (OSError, ValueError):
            self.notification.show("Aucune partie à charger")
            return
        self.start_new_game(MODE_PLAYER_VS_PLAYER)
        self.board = board
        pieces_in_hand = data.get("pieces_in_hand", [0, 0])
        scores = data.get("scores", [0, 0])
        for player, in_hand, score in zip((self.player_1, self.player_2), pieces_in_hand, scores):
            player.pieces_in_hand = in_hand
            player.score = score
        self.player_1.captured = STARTING_PIECES - self.player_2.pieces_in_hand - board.countPieces(BLACK_PIECE)
        self.player_2.captured = STARTING_PIECES - self.player_1.pieces_in_hand - board.countPieces(WHITE_PIECE)
        if data.get("current_player") == BLACK_PIECE:
            self.current_player = self.player_2
        self.update_mills()
        self.notification.show("Partie chargée")

    def on_save(self):
        """Save the game; return True if it worked."""
        if self.capture_cells:
            self.notification.show("Prenez d'abord un pion")
            return False
        try:
            self.board.save_to_json(state={
                "current_player": self.piece_of(self.current_player),
                "pieces_in_hand": [self.player_1.pieces_in_hand, self.player_2.pieces_in_hand],
                "scores": [self.player_1.score, self.player_2.score],
            })
        except OSError:
            self.notification.show("Erreur de sauvegarde")
            return False
        self.notification.show("Partie sauvegardée")
        return True

    def on_back_to_menu(self):
        """Save, then go to the menu; stay in the game if the save failed."""
        if self.on_save():
            self.on_menu()

    def on_help(self):
        self.current_screen = HELP_SCREEN

    def on_menu(self):
        self.current_screen = MENU_SCREEN

    def on_replay(self):
        """Start again in the same mode, keeping the scores."""
        scores = (self.player_1.score, self.player_2.score)
        self.start_new_game(self.game_mode)
        self.player_1.score, self.player_2.score = scores

    def end_game(self, winner):
        """Show the end screen; winner is self.player_1 or self.player_2."""
        self.winner = winner
        self.selected_cell = None

    def on_quit(self):
        self.running = False

    # ---------- Board selection and highlights ----------

    def piece_of(self, player):
        return WHITE_PIECE if player is self.player_1 else BLACK_PIECE

    def opponent(self):
        return self.player_2 if self.current_player is self.player_1 else self.player_1

    def is_flying(self):
        return self.current_player.pieces_in_hand == 0 and self.board.countPieces(self.piece_of(self.current_player)) == 3

    def on_board_click(self, position):
        """Place, move or take a piece according to the clicked cell."""
        cell = pixel_to_cell(self.screen, self.board, position)
        if cell is None:
            self.selected_cell = None
        elif self.capture_cells:
            if cell in self.capture_cells:
                self.take_piece(cell)
        elif self.current_player.pieces_in_hand > 0:
            if self.board.isValidEmptyCell(*cell):
                self.current_player.pieces_in_hand -= 1
                self.play(None, cell)
        elif self.selected_cell and cell in self.get_possible_cells():
            self.play(self.selected_cell, cell)
        elif self.board.get(*cell) == self.piece_of(self.current_player) and self.board.canPieceMove(cell, self.is_flying()):
            self.selected_cell = cell
        else:
            self.selected_cell = None

    def play(self, start, end):
        if start is not None:
            self.board.grid[start[0]][start[1]] = EMPTY_CELL
        self.board.grid[end[0]][end[1]] = self.piece_of(self.current_player)
        self.last_move = (start, end)
        self.selected_cell = None
        self.update_mills()
        if self.board.isInMill(*end):
            enemy = self.piece_of(self.opponent())
            self.capture_cells = [tuple(piece) for piece in self.board.getRemovablePieces(enemy)]
        if not self.capture_cells:
            self.next_turn()

    def take_piece(self, cell):
        self.board.grid[cell[0]][cell[1]] = EMPTY_CELL
        self.current_player.captured += 1
        self.capture_cells = []
        self.update_mills()
        self.next_turn()

    def update_mills(self):
        self.mills = [
            mill for mill in self.board.getMills()
            if self.board.get(*mill[0]) > 0 and all(self.board.get(*cell) == self.board.get(*mill[0]) for cell in mill)
        ]

    def next_turn(self):
        self.current_player = self.opponent()
        piece = self.piece_of(self.current_player)
        if self.current_player.pieces_in_hand == 0 and (
            self.board.countPieces(piece) < 3
            or not self.board.hasMovablePiece(piece, self.is_flying())
        ):
            winner = self.opponent()
            winner.score += 1
            self.end_game(winner)

    def get_possible_cells(self):
        """Return the (row, col) cells to outline in green."""
        if self.capture_cells:         # a piece must be taken first
            return []
        if self.current_player.pieces_in_hand > 0:
            return [
                (row, col)
                for row in range(GRID_SIZE)
                for col in range(GRID_SIZE)
                if self.board.get(row, col) == EMPTY_CELL
            ]
        if self.selected_cell:
            flying = self.is_flying()
            return [
                (row, col)
                for row in range(GRID_SIZE)
                for col in range(GRID_SIZE)
                if self.board.isValidEmptyCell(row, col)
                and self.board.isMovablePiece(self.selected_cell, (row, col), flying)
            ]
        return []

    def get_instruction(self):
        """Return the text telling the current player what to do."""
        if self.capture_cells:
            return CAPTURE_TEXT
        if self.current_player.pieces_in_hand > 0:
            return PLACE_TEXT
        return MOVE_TEXT

    # ---------- Main loop ----------

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
        elif self.current_screen == MENU_SCREEN:
            self.main_menu.handle_event(event)
        elif self.current_screen == HELP_SCREEN:
            self.help_screen.handle_event(event)
        elif self.winner:              # the board is frozen once the game is over
            self.end_screen.handle_event(event)
        else:
            self.save_button.handle_event(event)
            self.backToMenu_button.handle_event(event)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.on_board_click(event.pos)

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)
        if self.current_screen == MENU_SCREEN:
            self.main_menu.draw(self.screen, self.title_font, self.menu_font)
        elif self.current_screen == HELP_SCREEN:
            self.help_screen.draw(self.screen, self.title_font, self.menu_font)
        else:
            self.draw_game()
        self.notification.draw(self.screen, self.menu_font)
        pygame.display.flip()

    def draw_game(self):
        """Draw the game screen, with the end screen on top if the game is over."""
        draw_board(self.screen, self.board, self.mills)
        draw_last_move(self.screen, self.last_move)
        if not self.winner:
            self.draw_turn_helpers()
        draw_header(self.screen, self.font, self.current_player, self.player_1, self.player_2)
        draw_player_panel(self.screen, self.font, self.player_1, LEFT)
        draw_player_panel(self.screen, self.font, self.player_2, RIGHT)
        self.save_button.draw(self.screen, self.menu_font)
        self.backToMenu_button.draw(self.screen, self.menu_font)
        if self.winner:
            self.end_screen.draw(self.screen, self.title_font, self.menu_font, self.winner)

    def draw_turn_helpers(self):
        """Draw the outlines, the hover preview and the instruction of the turn."""
        possible_cells = self.get_possible_cells()
        draw_highlights(self.screen, possible_cells, POSSIBLE_COLOR)
        draw_highlights(self.screen, self.capture_cells, CAPTURE_COLOR)
        if self.selected_cell:
            draw_highlights(self.screen, [self.selected_cell], SELECTED_COLOR)

        hovered = pixel_to_cell(self.screen, self.board, pygame.mouse.get_pos())
        if hovered in possible_cells:
            draw_ghost_piece(self.screen, hovered, self.current_player.color)

        side = LEFT if self.current_player is self.player_1 else RIGHT
        draw_instruction(self.screen, self.menu_font, self.font, self.get_instruction(), side)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                self.handle_event(event)
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()


def run():
    """Open the window and run the display until it is closed."""
    App().run()
