import asyncio
import json
import os
from fastmcp import FastMCP

# Create FastMCP instance
mcp = FastMCP()

# Global game state
class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None
        # Use absolute path to ensure consistent state file location
        import os
        self.state_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "game_state.json")
        self.load_state()
        
    def save_state(self):
        """Save the current game state to file."""
        try:
            state = {
                "board": self.board,
                "current_player": self.current_player,
                "game_over": self.game_over,
                "winner": self.winner
            }
            with open(self.state_file, 'w') as f:
                json.dump(state, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save game state: {e}")
    
    def load_state(self):
        """Load game state from file."""
        try:
            if os.path.exists(self.state_file):
                with open(self.state_file, 'r') as f:
                    state = json.load(f)
                    self.board = state.get("board", [[' ' for _ in range(3)] for _ in range(3)])
                    self.current_player = state.get("current_player", 'X')
                    self.game_over = state.get("game_over", False)
                    self.winner = state.get("winner", None)
        except Exception as e:
            print(f"Warning: Could not load game state: {e}")
            # Initialize with default state if loading fails
            self.board = [[' ' for _ in range(3)] for _ in range(3)]
            self.current_player = 'X'
            self.game_over = False
            self.winner = None
        
    def new_game(self) -> str:
        """Start a new game."""
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None
        self.save_state()
        return self.show_board()
    
    def show_board(self) -> str:
        """Display the current board state."""
        board_str = "Current Board:\n"
        board_str += "  0 1 2\n"
        for i in range(3):
            board_str += f"{i} {'|'.join(self.board[i])}\n"
            if i < 2:
                board_str += "  -----\n"
        
        if self.game_over:
            if self.winner:
                board_str += f"\nGame Over! {self.winner} wins!"
            else:
                board_str += "\nGame Over! It's a draw!"
        else:
            board_str += f"\nNext player: {self.current_player}"
        
        return board_str
    
    def play_move(self, row: int, col: int) -> str:
        """Make a move at the specified position."""
        if self.game_over:
            return "Error: Game is already over. Start a new game."
        
        if not (0 <= row <= 2 and 0 <= col <= 2):
            return "Error: Invalid position. Row and column must be 0-2."
        
        if self.board[row][col] != ' ':
            return "Error: Position already occupied."
        
        # Make the move
        self.board[row][col] = self.current_player
        
        # Check for win
        if self._check_win(row, col):
            self.game_over = True
            self.winner = self.current_player
            self.save_state()
            return self.show_board()
        
        # Check for draw
        if self._is_board_full():
            self.game_over = True
            self.save_state()
            return self.show_board()
        
        # Switch players
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.save_state()
        return self.show_board()
    
    def _check_win(self, row: int, col: int) -> bool:
        """Check if the last move resulted in a win."""
        player = self.board[row][col]
        
        # Check row
        if all(self.board[row][c] == player for c in range(3)):
            return True
        
        # Check column
        if all(self.board[r][col] == player for r in range(3)):
            return True
        
        # Check diagonals
        if row == col and all(self.board[i][i] == player for i in range(3)):
            return True
        
        if row + col == 2 and all(self.board[i][2-i] == player for i in range(3)):
            return True
        
        return False
    
    def _is_board_full(self) -> bool:
        """Check if the board is full (draw)."""
        return all(self.board[r][c] != ' ' for r in range(3) for c in range(3))

# Global game instance
game = TicTacToe()

@mcp.tool()
def new_game() -> str:
    """Start a new Tic-Tac-Toe game."""
    return game.new_game()

@mcp.tool()
def show_board() -> str:
    """Display the current game board and status."""
    return game.show_board()

@mcp.tool()
def play_move(row: int, col: int) -> str:
    """Make a move at the specified position (row: 0-2, col: 0-2)."""
    return game.play_move(row, col)

if __name__ == "__main__":
    mcp.run(transport="stdio")
