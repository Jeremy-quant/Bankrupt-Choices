# this is the basic code of the game for stuff like buying selling and the gui this is not ai code I merely used Ai as a reference on what to do when I did not understand
#how to implement something but no part of this cody is copy pasted
import tkinter as tk
import time
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plot
import matplotlib
import threading
from tkinter import *
from PIL import Image ,ImageTk
value=10
x=10
money=10000
invidia=0
last_five=[value]
#this is js a quick function for updating the money you have and the number of stocks you hold in gui
def end():
     start_game.destroy()
     plot.close("all")
def end_menu():
     frame1.destroy()
     logo_label.destroy()


global new_money
def new_money():
    msg.set(f"${money}")
    stock_amount.set(F"holding {invidia} shares")

     
     


# this is the function for buying stocks and ensuring you have enough money
def buy_stocks(value,size):
    global money
    if (money<(int(value)*int(size))):
        nomoney.place(anchor="center",relx=0.5,rely=0.8)
        start_game.after(600,nomoney.place_forget)
        
        return "no"
    size=int(e.get())
    money=money-(value*int(size))
    global invidia
    invidia=invidia+size
    print(invidia)
    new_money()

    if money<=0 and (invidia)==0:
            fail.place(anchor="center", relx=0.5,rely=0.5)

#this is the function for selling stocks and ensuring everything that comes with that
def sell_stocks(value,size):
     global invidia
     if (invidia*value)<(value*int(size)):
          nostock.place(anchor="center",relx=0.5,rely=0.8)
          start_game.after(600,nostock.place_forget)

          return "no"
     size=int(e.get())
     global money
     money=money+(size*value)
     invidia=invidia-size    
     print(invidia)
     new_money()

def stock_change():
     day=["mon","tue","wed","thr","fri"]
     global value
     value= value+random.randint(-2,2)
     last_five.append(value)
     price_history=last_five[-5:]
     print(price_history)
     current_days=day[:len(price_history)]
     ax.clear()
     ax.plot(current_days,price_history)
     ax.set_facecolor("black")
     canvas.draw()
     start_game.after(3000,stock_change)
    



#this is the place where I put most of the gui
def main():
    end_menu()
    global start_game
    global fail
    fail=tk.Message(text="You went bankrupt, time to go get a real job",font=("helvetica",40),fg="white", bg="black")
    global nostock
    nostock=tk.Message(text="not enough stock",font=("helvetica",18),fg="white",bg="black")
    global nomoney
    nomoney=tk.Message(text="not enough money",font=("helvetica",18),fg="white",bg="black")
    fr=tk.Frame(start_game,bg="black")
    stats=tk.Frame(start_game,bg="black")
    global e
    e=tk.Entry(fr,font="helvetica")
    size=(e.get())
    b=tk.Button(fr,font="helvetica",text="Buy",bg="white")
    b.config(command=lambda :buy_stocks(value, e.get()))
    sel=tk.Button(fr,font="helvetica",text="Sell",bg="white")
    sel.config(command=lambda :sell_stocks(value, e.get()),fg="red")
    global msg
    msg=tk.StringVar(value=f"${money}")
    global display
    display = tk.Label(stats,textvariable=msg,font=("helvetica",30),fg="green",bg="black")
    global stock_amount
    stock_amount = tk.StringVar(value=f"holding {invidia} shares")
    stock_display= tk.Label(stats,textvariable=stock_amount,bg="black",fg="white",font=("helvetica",13))
    stats.place(anchor="ne",relx=0.99,rely=0.02)
    fr.place(anchor="sw",relx=0.01,rely=0.99)
    stock_display.pack(anchor="ne")
    display.pack(anchor="ne")
    e.pack(side="left",padx=10)
    b.pack(side="left",padx=10)
    sel.pack(side="left",padx=10)
    plot.style.use(["dark_background","bmh"])
    global fig,ax,canvas
    fig,ax= plot.subplots()
    canvas = FigureCanvasTkAgg(fig, master=start_game)
    canvas.get_tk_widget().place(anchor="nw",relx=0.01,rely=0.1,relheight=0.8, relwidth=0.85)
    stock_change()

start_game=tk.Tk()
start_game.title("Bankrupt Choices")
start_game.geometry("1600x900")
start_game.configure(bg="black")
logo = Image.open("assets/image.png")
logo.thumbnail((500,500),Image.Resampling.LANCZOS)
logo_image=ImageTk.PhotoImage(logo)
frame1=tk.Frame(start_game,bg="black")
start_button=tk.Button(frame1,text="Start Game",command=main,width=10,height=1,font=("helvetica",22))
stop_button=tk.Button(frame1,text="Exit",command=end,width=10,height=1,font=("helvetica",22),)
frame1.place(anchor="center",relx=0.5,rely=0.5)
logo_label=tk.Label(start_game,image=logo_image,highlightthickness=0,bd=0)
logo_label.place(anchor="center",relx=0.5,rely=0.2)
start_button.pack(padx=100,pady=10)
stop_button.pack(padx=100,pady=10)
start_game.protocol("WM_DELETE_WINDOW", end)
start_game.mainloop()








