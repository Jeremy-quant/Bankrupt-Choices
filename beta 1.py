# this is teh basic  code of teh game for stuff like buying selling and the gui this is not ai code I merely used Ai as a reference on what to do when I did not understand
#how to implement something but no part of this cody is copy pasted
import tkinter as tk
import time
money=10000
value = 10
invidia=0
global new_money
def new_money():
    msg.set(f"${money}")

     
     



def buy_stocks(value,size):
    global money
    if (money<(int(value)*int(size))):
        nomoney.place(anchor="center",relx=0.5,rely=0.8)
        win.after(600,nomoney.place_forget)
        
        return "no"
    size=int(e.get())
    money=money-(value*int(size))
    global invidia
    invidia=invidia+size
    print(invidia)
    new_money()

    if money<=0 :
            fail.place(anchor="center", relx=0.5,rely=0.5)


def sell_stocks(value,size):
     global invidia
     if (invidia*value)<(value*int(size)):
          nostock.place(anchor="center",relx=0.5,rely=0.8)
          win.after(600,nostock.place_forget)

          return "no"
     size=int(e.get())
     global money
     money=money+(size*value)
     invidia=invidia-size    
     print(invidia)
     new_money()
     
     
     

    
    


    
    











def main():
    global win
    win=tk.Tk()
    win.title("Bankrupt Choices")
    win.geometry("800x600")
    win.configure(bg="black")
    global fail
    fail=tk.Message(text="You went bankrupt, time to go get a real job",font=("helvetica",40),fg="white", bg="black")
    global nostock
    nostock=tk.Message(text="not enough stock",font=("helvetica",18),fg="white",bg="black")
    global nomoney
    nomoney=tk.Message(text="not enough money",font=("helvetica",18),fg="white",bg="black")
    fr=tk.Frame(win,bg="black")
    global e
    e=tk.Entry(fr,font="helvetica")
    size=(e.get())
    b=tk.Button(fr,font="helvetica",text="Buy",bg="white")
    b.config(command=lambda :buy_stocks(value, e.get()))
    sel=tk.Button(fr,font="helvetica",text="Sell",bg="white")
    sel.config(command=lambda :sell_stocks(value, e.get()))
    global msg
    msg=tk.StringVar(value=f"${money}")
    global display
    display = tk.Label(win,textvariable=msg,font=("helvetica",30),fg="green",bg="black")
    display.place(anchor="ne",relx=0.99,rely=0.01)
    fr.place(anchor="sw",relx=0.01,rely=0.99)
    e.pack(side="left",padx=10)
    b.pack(side="left",padx=10)
    sel.pack(side="left",padx=10)
    
        
    win.mainloop()
main()







