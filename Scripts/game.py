# Game file
from constants import Color

# Handles game state and logic, turns and win conditions


class Game:

    def __init__(self, board):
        self.board = board
        self.current_turn = Color.WHITE
        self.game_state = "playing"
    
    # Switches turn
    def switch_turns(self):
        if self.current_turn == Color.WHITE:
            self.current_turn = Color.BLACK
        elif self.current_turn == Color.BLACK:
            self.current_turn = Color.WHITE


     # Handles when a piece gets clicked by player
    def handle_click(self, mouse_x, mouse_y):
        # Gets board pos and piece
        row, col = self.board.get_cell_from_mouse(mouse_x, mouse_y)
        piece = self.board.grid[row][col]

        # Handles the selection of pieces
        # Select piece if same color as turn
        if piece and piece.color == self.current_turn:
            if piece == self.board.selected_piece:
                self.board.selected_piece = None
            else:
                self.board.selected_piece = piece
                piece.get_valid_moves(self.board.grid)

        elif self.board.selected_piece is not None:
            # Try to move piece to position
            moved = self.board.try_move(self.board.selected_piece, row, col)

            if moved:
                self.switch_turns()
    
    