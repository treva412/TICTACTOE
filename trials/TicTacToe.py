import tkinter as tk
from tkinter import messagebox, simpledialog


class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        return ' ' in self.board

    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        row_ind = square // 3
        row = self.board[row_ind * 3: (row_ind + 1) * 3]
        if all([spot == letter for spot in row]):
            return True
        col_ind = square % 3
        column = [self.board[col_ind + i * 3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        return False


class TicTacToeGUI:
    def __init__(self):
        self.game = TicTacToe()
        self.current_player = 'X'
        
        # Get player names
        self.player_x_name = simpledialog.askstring("Player X Name", "Enter name for Player X:", parent=self.window if hasattr(self, 'window') else None)
        if not self.player_x_name:
            self.player_x_name = "Player X"
            
        self.player_o_name = simpledialog.askstring("Player O Name", "Enter name for Player O:", parent=self.window if hasattr(self, 'window') else None)
        if not self.player_o_name:
            self.player_o_name = "Player O"
        
        # Create the pop-up window
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        self.window.configure(bg='black')
        self.window.resizable(False, False)
        
        # Center the window on screen
        window_width = 400
        window_height = 550
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Title label
        self.title_label = tk.Label(
            self.window,
            text="TIC TAC TOE",
            font=('Arial', 24, 'bold'),
            bg='black',
            fg='white'
        )
        self.title_label.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(
            self.window,
            text=f"{self.player_x_name}'s turn (X)",
            font=('Arial', 14),
            bg='black',
            fg='white'
        )
        self.status_label.pack(pady=10)
        
        # Game board frame
        self.board_frame = tk.Frame(self.window, bg='black')
        self.board_frame.pack(pady=20)
        
        # Create buttons for the board
        self.buttons = []
        for i in range(9):
            row = i // 3
            col = i % 3
            button = tk.Button(
                self.board_frame,
                text='',
                font=('Arial', 20, 'bold'),
                width=5,
                height=2,
                bg='black',
                fg='white',
                activebackground='#333333',
                activeforeground='white',
                highlightbackground='white',
                highlightcolor='white',
                highlightthickness=1,
                command=lambda idx=i: self.button_click(idx)
            )
            button.grid(row=row, column=col, padx=2, pady=2)
            self.buttons.append(button)
        
        # Reset button
        self.reset_button = tk.Button(
            self.window,
            text="New Game",
            font=('Arial', 12, 'bold'),
            bg='#333333',
            fg='white',
            activebackground='#555555',
            activeforeground='white',
            command=self.reset_game
        )
        self.reset_button.pack(pady=20)
        
        # Start the GUI
        self.window.mainloop()
    
    def get_current_player_name(self):
        if self.current_player == 'X':
            return self.player_x_name
        else:
            return self.player_o_name
    
    def button_click(self, index):
        if self.game.board[index] == ' ' and not self.game.current_winner:
            # Make the move
            if self.game.make_move(index, self.current_player):
                self.buttons[index].config(text=self.current_player)
                
                current_name = self.get_current_player_name()
                
                # Check for winner
                if self.game.current_winner:
                    self.status_label.config(text=f"{current_name} wins! 🎉")
                    self.highlight_winner()
                    messagebox.showinfo("Game Over", f"{current_name} wins!")
                elif not self.game.empty_squares():
                    self.status_label.config(text="It's a tie!")
                    messagebox.showinfo("Game Over", "It's a tie!")
                else:
                    # Switch players
                    self.current_player = 'O' if self.current_player == 'X' else 'X'
                    next_name = self.get_current_player_name()
                    self.status_label.config(text=f"{next_name}'s turn ({self.current_player})")
    
    def highlight_winner(self):
        for i in range(9):
            if self.game.board[i] == self.game.current_winner:
                self.buttons[i].config(bg='#004400')
    
    def reset_game(self):
        self.game = TicTacToe()
        self.current_player = 'X'
        self.status_label.config(text=f"{self.player_x_name}'s turn (X)")
        for button in self.buttons:
            button.config(text='', bg='black')


if __name__ == '__main__':
    # Create a temporary root window for the dialogs
    temp_root = tk.Tk()
    temp_root.withdraw()  # Hide the temporary window
    
    # Get player names before creating the game
    player_x_name = simpledialog.askstring("Player X Name", "Enter name for Player X:", parent=temp_root)
    if not player_x_name:
        player_x_name = "Player X"
        
    player_o_name = simpledialog.askstring("Player O Name", "Enter name for Player O:", parent=temp_root)
    if not player_o_name:
        player_o_name = "Player O"
    
    temp_root.destroy()  # Destroy the temporary window
    
    # Create the game with the names
    game_gui = TicTacToeGUI()
    game_gui.player_x_name = player_x_name
    game_gui.player_o_name = player_o_name
    game_gui.status_label.config(text=f"{player_x_name}'s turn (X)")
    game_gui.window.mainloop()