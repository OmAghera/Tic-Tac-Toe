import csv

class Records:
    # This class is used to save the results of the game and display them
    def __init__(self, file_name = 'Records.csv'):
        self.file_name = file_name
    # This function saves the results of the game
    def save_results(self, player1,player2,winner,date, time):

        with open(self.file_name, mode = 'a', newline = '') as file:
            write = csv.writer(file)
            write.writerow([player1, player2, winner, date, time])
    # This function displays the results of the game
    def show_results(self):

        results = []
        try:
            with open(self.file_name,mode="r") as file:
                read = csv.reader(file)
                results = list(read)
        except FileNotFoundError:
            pass
        return results