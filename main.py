import tkinter as tk
from Game_UI import gui

#Main function to run the game
def Main():
    root = tk.Tk()
    gui(root)
    root.mainloop()

if __name__ =='__main__':
    Main()