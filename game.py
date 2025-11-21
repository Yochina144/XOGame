import random

class XOGame:
    def __init__(self):
        self.reset_board()
        self.current_player = "X"
    
    def reset_board(self):
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        
    def print_board(self):
        for slot in self.board:
            print(str(slot))
    
    def get_available_positions(self):
        avail_position = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == " ":
                    avail_position.append((row, col))
        return avail_position
    
    def is_valid_move(self, r, c):
        if self.board[r][c] == " ":
            return True
        return False 
    def switch_player(self):
        if self.current_player == "X":
            self.current_player = "O"
            return
        self.current_player = "X"
        
    def make_move(self, r, c):
        if self.is_valid_move(r, c):
            self.board[r][c] = self.current_player
            self.switch_player()
            return True
        return False
        
    def make_random_move(self):
        if not self.get_available_positions():
            return None
        row, col = random.choice(self.get_available_positions())
        self.make_move(row, col)
        
    def check_winner(self):
        b = self.board

        for row in b:
            if row[0] == row[1] == row[2] != " ":
                return row[0]

        for col in range(3):
            if b[0][col] == b[1][col] == b[2][col] != " ":
                return b[0][col]

        if b[0][0] == b[1][1] == b[2][2] != " ":
            return b[0][0]
        if b[0][2] == b[1][1] == b[2][0] != " ":
            return b[0][2]

        return None
        
    def is_board_full(self):
        return len(self.get_available_positions()) == 0
        
    def is_game_over(self):
        return self.check_winner() is not None or self.is_board_full()
    
    def run_game(self):
        print("New XO game starts!\n")
        print("Initial board:")
        self.print_board()
        
        while not self.is_game_over():
            self.make_random_move()
            print("Next move:")
            self.print_board()
        
        winner = self.check_winner()
        print("Game over!")
        if winner:
            print(f"The winner is: {winner}")
        else:
            print("Result: Tie!")

        return winner
