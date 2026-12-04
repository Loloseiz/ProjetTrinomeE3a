"""Display constants shared by every part of the front-end."""

# Window
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
FPS = 60

# Board geometry
GAP = 100                        # pixels between two grid cells
GRID_SIZE = 7                    # the board is a 7x7 grid
CENTER_INDEX = GRID_SIZE // 2    # index of the middle cell (3)
SQUARE_COUNT = 3                 # outer, middle and inner squares
LINE_WIDTH = 5
DOT_RADIUS = GAP // 8            # size of the dots, follows the board size
BOARD_OFFSET_Y = 40              # moves the board down to leave room for the header

# Pieces and highlights (the bottom row is only 20 px away from the window edge)
PIECE_RADIUS = 14
PIECE_OUTLINE = 2                # dark outline around a piece
HIGHLIGHT_RADIUS = 20            # larger than a piece, so a gap separates them
HIGHLIGHT_WIDTH = 4
CLICK_RADIUS = GAP // 4          # how close to a cell a click must be
MILL_WIDTH = 11                  # thicker than the board lines
LAST_MOVE_HALF_SIDE = 20         # half side of the square around a cell
LAST_MOVE_START_WIDTH = 2        # thin square: where the piece comes from
LAST_MOVE_END_WIDTH = 4          # thick square: where the piece went
GHOST_ALPHA = 110                # opacity of the hover preview (0 to 255)

# Grid values (same meaning as in board.py)
NO_CELL = -1
EMPTY_CELL = 0
WHITE_PIECE = 1
BLACK_PIECE = 2

# Colors
BACKGROUND_COLOR = "#EDE8D0"
LINE_COLOR = "black"
TEXT_COLOR = "black"
POSSIBLE_COLOR = "green"         # where the current player can place or move
CAPTURE_COLOR = "red"            # pieces that can be taken
SELECTED_COLOR = "blue"          # piece picked to be moved
MILL_COLOR = "orange"            # line of 3 aligned pieces
LAST_MOVE_COLOR = "purple"       # square marks of the last move
WHITE_COLOR = "yellow"
BLACK_COLOR = "red"
WHITE_COLOR_NAME = "Jaune"       # name shown in the header, keep it in sync with WHITE_COLOR
BLACK_COLOR_NAME = "Rouge"       # name shown in the header, keep it in sync with BLACK_COLOR

# Player panels
MARGIN = 20                      # distance between a panel and the window edges
FONT_SIZE = 36
PLAYER_ICON_RADIUS = 12          # colored circle shown next to the player name
PLAYER_ICON_OUTLINE = 2          # outline so a light color stays visible
ICON_TEXT_SPACING = 10           # space between a colored icon and its text
STARTING_PIECES = 9              # each player starts with 9 pieces

# Buttons (save button in game, main menu buttons)
BUTTON_WIDTH = 220               # save button in the bottom-left corner
MAIN_MENU_BUTTON_WIDTH = 320     # buttons of the main menu
BUTTON_HEIGHT = 50
BUTTON_SPACING = 10              # vertical space between two buttons
BUTTON_BORDER_WIDTH = 2
BUTTON_BORDER_RADIUS = 8         # rounded corners
BUTTON_COLOR = "#D8D0B0"
BUTTON_HOVER_COLOR = "#C4B98F"   # color when the mouse is over the button
MENU_FONT_SIZE = 30

# Main menu
GAME_TITLE = "Marelle"
TITLE_FONT_SIZE = 110
TITLE_TOP = 130                  # y position of the title center
MAIN_MENU_TOP = 260              # y position of the first main menu button

# Game modes chosen in the main menu (read by the back-end)
MODE_PLAYER_VS_PLAYER = "player_vs_player"
MODE_PLAYER_VS_BOT = "player_vs_bot"

# End screen and help screen
OVERLAY_ALPHA = 220              # opacity of the veil behind the end screen
END_MESSAGE_TOP = 230            # y position of the winner message center
END_BUTTONS_TOP = 380            # y position of the first end screen button
HELP_TITLE_TOP = 60
HELP_TEXT_TOP = 120
HELP_TEXT_LEFT = 140
HELP_LINE_SPACING = 1.6          # distance between two lines, in line heights
LINK_COLOR = "blue"              # clickable link of the help screen

# Notification (temporary message in the bottom-right corner)
NOTIFICATION_DURATION_MS = 3000  # how long a message stays on screen
