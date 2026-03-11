from tkinter import *
from tkinter import messagebox
from Game_logic import game_logic
from File_manager import Records
from datetime import datetime 
from PIL import ImageTk, Image



class gui(game_logic, Records) :
    #Initializes the GUI and sets up the main window.
    def __init__(self, root):
        self.root = root
        
        self.my_img = ImageTk.PhotoImage(Image.open('main_bg.jpg'))
        self.my_label = Label(image=self.my_img)
        self.my_label.place(relx=0.5,rely=0.6, anchor="center")

        self.root.title('Tic-Tac-Toe')
        self.root.state('zoomed')
        self.root.configure(bg= 'white')


        self.start_button  = Button(self.root, text='New Game', font = ('helvetica',18,'bold'), command = self.pvp, bg='black', fg= 'white', borderwidth=7)
        self.records_button = Button(self.root, text='Records', font = ('helvetica',18,'bold'),padx = 13, command = self.records, bg='black', fg= 'white', borderwidth=7)
        
        
        self.start_button.place(relx=0.5, rely=0.45, anchor=CENTER)
        self.records_button.place(relx=0.5, rely=0.55, anchor=CENTER)
        
    #Manages or displays game records.
    def records(self):
        self.result_window = Tk()
        self.result_window.geometry('1100x630+300+150')
        self.result_window.configure(bg= '#ADD8E6', highlightthickness=6, highlightbackground='black')
        self.result_window.title('Results')
        record_list = Records().show_results()
        heading_list = ['Player1', 'Player2', 'Winner', 'Date', 'Time']
        
        Label(self.result_window, text="Game Results", font=('cooper', 25, 'bold'), bg = '#00008B', fg = '#FFFFFF',highlightbackground= '#00008B', highlightthickness= 4 ).grid(row=0, column=0, pady=(10, 20), columnspan=5)
        
        for i in range(5):
            Label(self.result_window, text=heading_list[i], font=('cooper', 16, 'bold'), bg = '#D3D3D3', fg = '#000000', highlightthickness= 2, highlightbackground= '#00008B').grid(row=1, column=i, padx=(0, 10), pady = (0, 10))
        
        frame = Frame(self.result_window, highlightthickness= 3, highlightbackground= 'black')
        frame.grid(row=3, column=0, columnspan=5, padx=40)
        
        scrollbar = Scrollbar(frame, orient='vertical', bg = '#A9A9A9')
        result_table = Listbox(frame, width=90, height=20, yscrollcommand=scrollbar.set, font=('courier', 14), bg= '#FFFFFF', fg = '#000000')
        mainmenu_button = Button(self.result_window, text='Main Menu', font = ('cooper', 14, 'bold'), command=self.main_menu, bg='#00008B', fg='#FFFFFF')
        mainmenu_button.grid(row=4, column=2)
        scrollbar.config(command=result_table.yview)
        scrollbar.pack(side='right', fill='y')
        result_table.pack(side='top', fill='both', expand=True)
        
        for result in record_list:
            player1, player2, winner, date, time = result
            result_table.insert(END, f"{player1:<23}{player2:<21}{winner:<18}{date:<19}{time}")

    #Returns to the main menu    
    def main_menu(self):
         self.result_window.destroy()

    # Manage the player vs player game mode 
    def pvp(self):

        self.name = Toplevel(self.root)
        self.name.configure(bg= 'light green')
        self.name.title('Player Names')
        self.name.transient(self.root)
        self.name.geometry('400x220+700+300')
        
        label2 =  Label(self.name, text = 'Enter your names', font =('cooper',15, 'bold'), bg = 'gray25', fg = 'white', highlightthickness= 4, highlightbackground= 'black' )
        label2.grid(row = 0,column = 0, columnspan = 4, pady = (0, 20), padx = (60, 0))
        
        label_p1 = Label(self.name,text = 'Player1 (O): ', font =('cooper', 15), bg = 'light green')
        label_p2 = Label(self.name,text = 'Player2 (X): ', font =('cooper', 15), bg = 'light green')
       
        label_p1.grid(row = 1,column = 0, pady =(0,10))
        label_p2.grid(row = 2,column = 0)

        start = Button(self.name, text ='Start', font = ('cooper', 15, 'bold'), command = self.start_game, borderwidth=5, bg = 'black', fg = 'white')
        start.grid(row = 3,column = 1, pady = (30,0))
      
        self.p1_entry = Entry(self.name, font = ('cooper',14, 'bold'))
        self.p2_entry = Entry(self.name, font = ('cooper',14, 'bold'))

        self.p1_entry.grid(row = 1, column =1,columnspan =2)
        self.p2_entry.grid(row = 2, column =1, columnspan =2)

    #starts game    
    def start_game(self):
        self.p1 = self.p1_entry.get()
        self.p2 = self.p2_entry.get()
        
        if self.p1 != self.p2 and self.p1 != '' and self.p2 != '':    
            self.name.destroy()
            self.root.configure(bg = '#f5deb3')
            self.start_button.destroy()
            self.records_button.destroy()
            self.my_label.destroy()
            self.my_img= ImageTk.PhotoImage(Image.open('grid_bg.png').resize((1570,1000)))
            self.my_label4 = Label(image = self.my_img)
            self.my_label4.place(relx=0.5, rely=0.5, anchor='center')

            self.label4 = Label(self.root, text = f"{self.p1}'s turn (O)", font = ('cooper', 25, 'bold'), bg = 'navajo white', fg = 'red')
            self.label4.place(relx = 0.445, rely= 0.2)
            self.exit_button = Button(self.root, text ='Exit',bg = 'red', font=('helvetica',18,'bold'), command =lambda: self.exit(1))
            self.exit_button.grid(row =0, column=0)
        
            self.frame2 = Frame(self.root)
            self.frame2.place(relx=0.5,rely=0.5, anchor=CENTER)
            self.b11 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b11,1))
            self.b12 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b12,2))
            self.b13 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b13,3))
            self.b21 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b21,4))
            self.b22 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b22,5))
            self.b23 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b23,6))
            self.b31 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b31,7))
            self.b32 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b32,8))
            self.b33 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b33,9))

            self.b11.grid(row = 2, column =1)
            self.b12.grid(row = 2, column =2)
            self.b13.grid(row = 2, column =3)
            self.b21.grid(row = 3, column =1)
            self.b22.grid(row = 3, column =2)
            self.b23.grid(row = 3, column =3)
            self.b31.grid(row = 4, column =1)
            self.b32.grid(row = 4, column =2)
            self.b33.grid(row = 4, column =3)
        
        else:
            messagebox.showerror('Name Error','(i) player name cannot be left empty or \n(ii) player names cannot be same ')

        self.button_list = [[],[]]

    #Restarts game
    def Restart(self):
        self.gameover.destroy()
        self.b11.destroy()
        self.b12.destroy()
        self.b13.destroy()
        self.b21.destroy()
        self.b22.destroy()
        self.b23.destroy()
        self.b31.destroy()
        self.b32.destroy()
        self.b33.destroy()   

       
        self.b11 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b11,1))
        self.b12 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b12,2))
        self.b13 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b13,3))
        self.b21 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b21,4))
        self.b22 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b22,5))
        self.b23 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b23,6))
        self.b31 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b31,7))
        self.b32 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b32,8))
        self.b33 = Button(self.frame2, padx = 50, pady = 40, command =lambda: self.press_button(self.b33,9))

        self.b11.grid(row = 2, column =1)
        self.b12.grid(row = 2, column =2)
        self.b13.grid(row = 2, column =3)
        self.b21.grid(row = 3, column =1)
        self.b22.grid(row = 3, column =2)
        self.b23.grid(row = 3, column =3)
        self.b31.grid(row = 4, column =1)
        self.b32.grid(row = 4, column =2)
        self.b33.grid(row = 4, column =3)

        self.button_list = [[],[]]

    #Displays a game over window when the player wins
    def game_over_win(self):
            for widget in self.frame2.winfo_children():
                widget['state'] = DISABLED
            
            self.gameover = Toplevel(self.root)
            self.gameover.transient(self.root)
            self.gameover.geometry('200x120+750+300')
            self.gameover.title('Game Over')
            self.gameover.configure(bg = 'light green')
           
            label5 = Label(self.gameover, text = f'{self.winner} won!!', font = ('cooper', 18, 'bold'), bg = 'maroon',fg = 'white', highlightbackground= 'black', highlightthickness= 3)
            restart = Button(self.gameover, text = 'Restart', command = self.Restart, padx = 5, font = ('cooper', 10), borderwidth=5, bg = 'black', fg = 'white')
            exit = Button(self.gameover, text = 'Exit', command= lambda: self.exit(2), padx = 15, font = ('cooper', 10),borderwidth=5, bg = 'black', fg = 'white')
           
            label5.grid(row =0, column=0, columnspan=2, padx = (30,0), pady = (20, 15))
            restart.grid(row=1, column=0, padx = (25,20))
            exit.grid(row=1, column=1)
            Records().save_results(self.p1, self.p2, self.winner, datetime.now().date(),datetime.now().strftime('%H:%M:%S'))
            

    #Displays a game over window when the game ends in a draw
    def game_over_draw(self):
            for widget in self.frame2.winfo_children():
                widget['state'] = DISABLED           
            
            
            self.gameover = Toplevel(self.root)
            self.gameover.transient(self.root)
            self.gameover.geometry('200x100+750+300')
            self.gameover.title('Game Over')
          
            label5 = Label(self.gameover, text = "It's a draw", font = ('cooper', 16))
            restart = Button(self.gameover, text = 'Restart', command = self.Restart, padx = 5, font = ('cooper', 10), bg = 'light blue')
            exit = Button(self.gameover, text = 'Exit', command= lambda: self.exit(2), padx = 15, font = ('cooper', 10), bg = 'light blue')
           
            label5.grid(row =0, column=0, columnspan=2, padx = (30,0), pady = (20, 15))
            restart.grid(row=1, column=0, padx = (30,20))
            exit.grid(row=1, column=1)

            Records().save_results(self.p1, self.p2, 'Draw', datetime.now().date(),datetime.now().time())

    #Manages the button press events
    def press_button(self, a, b):
        #If the Label4 text is equal to the player1's turn, the button is assigned 'o' and the Label4 text is changed to player2's turn
        if self.label4.cget('text') == f"{self.p1}'s turn (O)":
            self.button_list[0].append(b)
            super().winning_conditon(self.button_list, self.p1, self.p2)
            a.config(text="O" , font =('cooper', 25), padx= 28, pady = 19.49, state=DISABLED)
            self.label4.config(text = f"{self.p2}'s turn (X)")
        #if the Label4 text is equal to player2's turn, the button is assigned 'x' and the Label4 text is changed to player1's turn   
        else:
            self.button_list[1].append(b)
            super().winning_conditon(self.button_list, self.p1, self.p2)
            self.label4.config(text = f"{self.p1}'s turn (O)")
            a.config(text="X", font =("cooper",25), padx= 31, pady = 19.49, state= DISABLED)

    #Manages the exit button, exits to the main menu
    def exit(self, x):
        self.response = messagebox.askyesno('EXIT', 'Are you sure you want to exit game?')
        if self.response == 1 :
            if x == 2:
                self.gameover.destroy()
            self.root.configure(bg = 'white')
            self.exit_button.destroy()
            self.b11.destroy()
            self.b12.destroy()
            self.b13.destroy()
            self.b21.destroy()
            self.b22.destroy()
            self.b23.destroy()
            self.b31.destroy()
            self.b32.destroy()
            self.b33.destroy()
            self.label4.destroy()
            self.frame2.destroy()
            self.my_label4.destroy()
            self.my_img = ImageTk.PhotoImage(Image.open('main_bg.jpg'))
            self.my_label = Label(image=self.my_img)
            self.my_label.place(relx=0.5,rely=0.6, anchor="center")

            self.start_button  = Button(self.root, text='New Game', font = ('helvetica',18,'bold'), command = self.pvp, bg='black', fg= 'white', borderwidth=7)
            self.records_button = Button(self.root, text='Records', font = ('helvetica',18,'bold'),padx = 13, command = self.records, bg='black', fg= 'white', borderwidth=7)
        
        
            self.start_button.place(relx=0.5, rely=0.45, anchor=CENTER)
            self.records_button.place(relx=0.5, rely=0.55, anchor=CENTER)

    





            