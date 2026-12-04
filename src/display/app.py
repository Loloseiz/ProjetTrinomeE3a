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
        self.save_button = Button(save_rect, "Sauvegarder", self.on_save)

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
        # Placeholder values until the game logic (back-end) provides them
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
        self.start_new_game(MODE_PLAYER_VS_BOT)

    # TODO back-end: call the real load function, fill self.board, self.player_1,
    # self.player_2, self.current_player and self.game_mode with the loaded values,
    # then switch to GAME_SCREEN. Show the error with self.notification if it fails.
    def on_load(self):
        self.notification.show("Chargement indisponible")

    # TODO back-end: call the real save function, then show
    # "Partie sauvegardée" (or the error). Keep messages short (~300 px free).
    def on_save(self):
        self.notification.show("Sauvegarde indisponible")

    def on_help(self):
        self.current_screen = HELP_SCREEN

    def on_menu(self):
        self.current_screen = MENU_SCREEN

    def on_replay(self):
        """Start again in the same mode, keeping the scores."""
        scores = (self.player_1.score, self.player_2.score)
        self.start_new_game(self.game_mode)
        self.player_1.score, self.player_2.score = scores

    # TODO back-end: call this when a player wins, after updating their score.
    def end_game(self, winner):
        """Show the end screen; winner is self.player_1 or self.player_2."""
        self.winner = winner
        self.selected_cell = None

    def on_quit(self):
        self.running = False

    # ---------- Board selection and highlights ----------

    def on_board_click(self, position):
        """Select the clicked piece if it can be moved, otherwise unselect."""
        cell = pixel_to_cell(self.screen, self.board, position)
        own_piece = WHITE_PIECE if self.current_player is self.player_1 else BLACK_PIECE
        # Pieces can only be moved once they have all been placed
        if cell and self.current_player.pieces_in_hand == 0 and self.board.get(*cell) == own_piece:
            self.selected_cell = cell
        else:
            self.selected_cell = None
        # TODO back-end: place, move or take a piece according to the clicked cell,
        # then set self.last_move and self.mills. Fill self.capture_cells when a
        # piece can be taken (empty it afterwards).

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
            # TODO back-end: return the cells where self.selected_cell can move
            return []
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
