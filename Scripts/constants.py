# Constant file
import os
from enum import Enum

# Holds constant values like:
#   - Assets paths
#   - Dimensions
#   - Colors


# Path directories
ASSETS = "Projects/ChessGame/Assets" # Change based on project layout

# Asset paths
BACKGROUND = os.path.join(ASSETS, "rect-8x8.png")
BLACK_BISHOP = os.path.join(ASSETS, "black-bishop.png")
BLACK_KING = os.path.join(ASSETS, "black-king.png")
BLACK_KNIGHT = os.path.join(ASSETS, "black-knight.png")
BLACK_PAWN = os.path.join(ASSETS, "black-pawn.png")
BLACK_QUEEN = os.path.join(ASSETS, "black-queen.png")
BLACK_ROOK = os.path.join(ASSETS, "black-rook.png")
WHITE_BISHOP = os.path.join(ASSETS, "white-bishop.png")
WHITE_KING = os.path.join(ASSETS, "white-king.png")
WHITE_KNIGHT = os.path.join(ASSETS, "white-knight.png")
WHITE_PAWN = os.path.join(ASSETS, "white-pawn.png")
WHITE_QUEEN = os.path.join(ASSETS, "white-queen.png")
WHITE_ROOK = os.path.join(ASSETS, "white-rook.png")


# Dimension constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
TILE_SIZE = 98
EDGE_SIZE = 8

FPS = 60


# Color constants
class Color(Enum):
    WHITE = 0
    BLACK = 1