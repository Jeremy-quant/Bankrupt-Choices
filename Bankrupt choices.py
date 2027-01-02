# this is the basic code of the game for stuff like buying selling and the gui this is not ai code I merely used Ai as a reference on what to do when I did not understand
#how to implement something but no part of this cody is copy pasted
import tkinter as tk
import time
from tkinter import font
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plot
import matplotlib
import threading
from tkinter import *
from PIL import Image ,ImageTk
import random
import pygame

#this is js a quick function for updating the money you have and the number of stocks you hold in gui
def end():
     on_click()
     start_game.destroy()
     plot.close("all")
def end_menu():
     frame1.destroy()
     logo_label.destroy()
     on_click()


global new_money
def new_money():
    msg.set(f"${money}")
    stock_amount.set(F"holding {invidia} shares")

def upgrades_menu():
     fr.place_forget()
     stats.place_forget()
     canvas.get_tk_widget().place_forget()
     upgrades_button.place_forget()
     global stocks,speed_msg
     stocks=tk.Button(text="Stock",fg="black",font=("helvetica",14))
     stocks.pack(anchor="nw",padx=10,pady=10)
     stocks.config(command=lambda :back_to_stocks())
     global speed_upgrade,variation_upgrade
     speed_upgrade=tk.Frame(start_game,bg="white")
     variation_upgrade=tk.Frame(start_game,bg="white")
     speed_msg=tk.Message(speed_upgrade,text="NEED for speed         \n[-100ms for stock change]",font=("helvetica",14),)
     variation_msg=tk.Message(variation_upgrade,text="stocks go brrrrrr\n\n[increases stock variation both ways by one]",font=("helvetica",14),)
     global speed_button,variation_button
     speed_button=tk.Button(speed_upgrade,text="$4000",fg="green",font=("helvetica",14),command=in_speed)
     variation_button=tk.Button(variation_upgrade,text="$10000",fg="green",font=("helvetica",14),command=variation)
     stats.place(anchor="ne",relx=0.99,rely=0.01)
     speed_upgrade.pack(fill="x",pady=25)
     speed_button.pack(side="right",padx=10)
     speed_msg.pack(side="left",padx=10)
     variation_upgrade.pack(fill="x",pady=5)
     variation_msg.pack(side="left",padx=10)
     variation_button.pack(side="right",padx=10)
     on_click()


def back_to_stocks():
     speed_upgrade.pack_forget()
     variation_upgrade.pack_forget()
     global stocks
     stocks.pack_forget()
     stats.place(anchor="ne",relx=0.99,rely=0.02)
     fr.place(anchor="sw",relx=0.01,rely=0.99)
     e.pack(side="left",padx=10)
     global b
     b.pack(side="left",padx=10)
     global sel
     sel.pack(side="left",padx=10)
     global fig,ax,canvas
     canvas.get_tk_widget().place(anchor="nw",relx=0.01,rely=0.1,relheight=0.8, relwidth=0.85)
     upgrades_button.place(anchor="nw",relx=0.01,rely=0.01)
     on_click()


     
     


     
     


# this is the function for buying stocks and ensuring you have enough money
def buy_stocks(value,size):
    if not size:
         return
    global money
    if (money<(int(value)*int(size))):
        nomoney.place(anchor="center",relx=0.5,rely=0.8)
        start_game.after(600,nomoney.place_forget)
        nomoney.lift()
        
        return "no"
    size=int(e.get())
    money=money-(value*int(size))
    global invidia
    invidia=invidia+size
    print(invidia)
    on_money_click()
    new_money()

    check_bankrupt()

#this is the function for selling stocks and ensuring everything that comes with that
def sell_stocks(value,size):
     if not size:
          return
     global invidia
     if (invidia*value)<(value*int(size)):
          nostock.place(anchor="center",relx=0.5,rely=0.8)
          start_game.after(600,nostock.place_forget)
          nostock.lift()

          return "no"
     size=int(e.get())
     global money
     money=money+(size*value)
     invidia=invidia-size    
     print(invidia)
     on_money_click()
     new_money()

def stock_change():
     day=["mon","tue","wed","thr","fri"]
     global value
     value= value+random.randint(variation_1,variation_2)
     if value<= 0:
          value=1
     last_five.append(value)
     global price_history
     price_history=last_five[-5:]
     print(price_history)
     current_days=day[:len(price_history)]
     ax.clear()
     ax.plot(current_days,price_history)
     ax.set_facecolor("black")
     canvas.draw()
     global timer
     timer = start_game.after(speed,stock_change)
     msg_invidia.set(f"stock-${value}")
     check_bankrupt()

def in_speed():
     global speed,money
     if money>=4000:
         speed=speed-100
         money=money-4000
         on_money_click()
         check_bankrupt()
         if speed==500:
          speed_button.config(text="MAX",fg="red",bg="#4E4E4E",state="disabled")
     else:
          nomoney.place(anchor="center",relx=0.5,rely=0.8)
          start_game.after(600,nomoney.place_forget)

          
     new_money()

def check_bankrupt():
     global endbank_image,endbank_label
     if (value*invidia)+money<=1000 and endbank_label==None:
          endbank=Image.open("assets/YouWentBankrupt.png")
          endbank_image=ImageTk.PhotoImage(endbank)
          endbank_label=tk.Label(start_game,image=endbank_image,highlightthickness=0,bd=0)
          endbank_label.lift()
          endbank_label.place(anchor="center",relx=0.5,rely=0.5)
          b.config(text="Buy",fg="black",bg="#4E4E4E",state="disabled")
          sel.config(text="Sell",fg="black",bg="#4E4E4E",state="disabled")
          upgrades_button.config(text="upgrades",fg="black",bg="#4E4E4E",state="disabled")
          e.config(fg="black",bg="#4E4E4E",state="disabled")
          if speed_button is not None and stocks is not None:
              speed_button.config(bg="#4E4E4E",state="disabled")
              stocks.config(text="Stocks",bg="#4E4E4E",state="disabled")
              variation_button.config(bg="#4E4E4E",state="disabled")

def back_to_main():
     global logo_image,frame1,logo_label,timer,endbank_label
     if timer is not None:
          start_game.after_cancel(timer)
          timer =None
     exit_button.place_forget()
     fr.place_forget()
     stats.place_forget()
     canvas.get_tk_widget().place_forget()
     upgrades_button.place_forget()
     if stocks is not None:
          stocks.pack_forget()
          stats.place_forget()
          speed_upgrade.pack_forget()
          variation_upgrade.pack_forget()
     if (value*invidia)+money<=1000:
          endbank_label.place_forget()
          endbank_label=None
     logo = Image.open("assets/image.png")
     logo.thumbnail((500,500),Image.Resampling.LANCZOS)
     logo_image=ImageTk.PhotoImage(logo)
     frame1=tk.Frame(start_game,bg="black")
     start_button=tk.Button(frame1,text="Start Game",command=main,width=10,height=1,font=(defualt_font.cget("family"),22))
     stop_button=tk.Button(frame1,text="Exit",command=end,width=10,height=1,font=(defualt_font.cget("family"),22))
     frame1.place(anchor="center",relx=0.5,rely=0.5)
     logo_label=tk.Label(start_game,image=logo_image,highlightthickness=0,bd=0)
     logo_label.place(anchor="center",relx=0.5,rely=0.2)
     start_button.pack(padx=100,pady=10)
     stop_button.pack(padx=100,pady=10)
     on_click()

def on_money_click():
     money_sound.play()
def on_click():
     click_sound.play()

def variation():
     global money,variation_1,variation_2
     if money>=10000:
          money=money-10000
          variation_1=variation_1-1
          variation_2=variation_2+1
          on_money_click()
          check_bankrupt()
          new_money()
     else:
          nomoney.place(anchor="center",relx=0.5,rely=0.8)
          start_game.after(600,nomoney.place_forget)
     if variation_1==-15:
          variation_button.config(text="MAX",state="disabled",bg="gray")
          


   
          



#this is the place where I put most of the gui
def main():
    end_menu()
    global value,x,money,invidia,last_five,speed,speed_button,stocks,endbank_label,variation_1,variation_2
    value=10
    variation_1=-3
    variation_2=4
    x=10
    money=10000
    invidia=0
    last_five=[value]
    speed=3000
    speed_button=None
    stocks=None
    endbank_label=None
    global start_game
    global fail
    fail=tk.Message(text="You went bankrupt, time to go get a real job",font=(defualt_font.cget("family"),40),fg="white", bg="black")
    global nostock
    nostock=tk.Message(text="not enough stock",font=(defualt_font.cget("family"),18),fg="white",bg="black")
    global nomoney
    nomoney=tk.Message(text="not enough money",font=(defualt_font.cget("family"),18),fg="white",bg="black")
    global fr
    fr=tk.Frame(start_game,bg="black")
    global upgrades_button
    upgrades_button= tk.Button(start_game,text="Upgrades",font="helvetica")
    upgrades_button.config(command=lambda :upgrades_menu())
    global stats
    stats=tk.Frame(start_game,bg="black")
    global e
    vcmd = (start_game.register(lambda P: P == "" or (P.isdigit() and int(P) > 0)), '%P')
    e=tk.Entry(fr,font="helvetica",validate="key",validatecommand=vcmd)
    global b,sel
    b=tk.Button(fr,font="helvetica",text="Buy",bg="white")
    b.config(command=lambda :buy_stocks(value, e.get()))
    sel=tk.Button(fr,font="helvetica",text="Sell",bg="white")
    sel.config(command=lambda :sell_stocks(value, e.get()),fg="red")
    global msg,msg_invidia
    msg=tk.StringVar(value=f"${money}")
    msg_invidia=tk.StringVar(value=f"stock-${value}")
    global display,display_invidia
    display_invidia=tk.Label(stats,textvariable=msg_invidia,font=(defualt_font.cget("family"),20),fg="white",bg="black")
    display = tk.Label(stats,textvariable=msg,font=(defualt_font.cget("family"),30),fg="green",bg="black")
    global stock_amount
    stock_amount = tk.StringVar(value=f"holding {invidia} shares")
    global stock_display
    stock_display= tk.Label(stats,textvariable=stock_amount,bg="black",fg="white",font=(defualt_font.cget("family"),13))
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
    canvas.get_tk_widget().place(anchor="nw",relx=0.01,rely=0.1,relheight=0.8, relwidth=0.85,)
    upgrades_button.place(anchor="nw",relx=0.01,rely=0.01)
    global exit_button
    exit_button=tk.Button(text="exit",bg="white",fg="black",font=(defualt_font.cget("family")),command=lambda :back_to_main())
    exit_button.place(anchor="nw", relx=0.08, rely=0.01)
    display_invidia.pack(anchor="ne")
    stock_change()

start_game=tk.Tk()
defualt_font=font.nametofont("TkDefaultFont")
defualt_font.configure(family="helvetica")
start_game.title("Bankrupt Choices")
start_game.geometry("1600x900")
start_game.configure(bg="black")
pygame.mixer.init()
money_sound=pygame.mixer.Sound("assets/money.mp3")
click_sound=pygame.mixer.Sound("assets/click.mp3")
logo = Image.open("assets/image.png")
logo.thumbnail((500,500),Image.Resampling.LANCZOS)
logo_image=ImageTk.PhotoImage(logo)
frame1=tk.Frame(start_game,bg="black")
start_button=tk.Button(frame1,text="Start Game",command=main,width=10,height=1,font=(defualt_font.cget("family"),22))
stop_button=tk.Button(frame1,text="Exit",command=end,width=10,height=1,font=(defualt_font.cget("family"),22))
frame1.place(anchor="center",relx=0.5,rely=0.5)
logo_label=tk.Label(start_game,image=logo_image,highlightthickness=0,bd=0)
logo_label.place(anchor="center",relx=0.5,rely=0.2)
start_button.pack(padx=100,pady=10)
stop_button.pack(padx=100,pady=10)
start_game.protocol("WM_DELETE_WINDOW", end)
start_game.mainloop()









