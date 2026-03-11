class game_logic :
    def game_over_win(self):
        pass
    def game_over_draw(self):
        pass
    # This class is used to check the winning condition of the game
    def winning_conditon(self, button_list, p1, p2):
        l = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[3,5,7]] # List of all possible winning combinations
        winner_found = False # Variable to check if the winner is found
        for combination in l:
            if all(move in button_list[0] for move in combination): # if all the moves in the combination are in the player1's list, player1 wins
                self.winner = p1
                self.game_over_win()
                return

            if all(move in button_list[1] for move in combination): # if all the moves in the combination are in the player2's list, player2 wins
                self.winner = p2
                self.game_over_win()

        if not winner_found and len(button_list[0]) + len(button_list[1]) == 9: # if no winner is found and all the buttons are clicked, it is a draw
            self.game_over_draw()